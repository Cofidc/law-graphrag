"""阶段 4：生成、引用核对、拒答门控与要点评分（设计 docs/生成与拒答设计.md v0.2）。

默认只跑调参集（split=tune 的 30 题 + data/testset/refusal_tune.jsonl 的 15 题）。
--split test 必须显式加 --confirm-test；测试集证据只读 3D 已保存的前 10（D 组按 v0.3 重排），不重跑检索。
"""
import argparse
import json
import os
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout
from pathlib import Path
from statistics import mean

import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.generation.answer import generate_answer, is_refusal, refusal_text
from src.generation.evidence import Corpus, RelationGraph
from src.generation.grade import grade_answer
from src.generation.llm import GRADER_MODEL, BillingBlocked, StreamClient
from src.generation.refusal import final_refused, pre_refuse
from src.kg.api import CachedCalls, DeepSeek, call_summary
from src.retrieval.corpus import read_jsonl
from src.retrieval.graph import DATA

INTENT_TIMEOUT = 5.0
TAU = 0.6377743184566498  # 4A 在调参集上选定并冻结（可答题第 1 名余弦的 5% 分位）
# 已保存的各组前 10（设计 v0.2 第 7 节）：A、B、C 用各自默认顺序，D 取 D − 意图（v0.2 顺序）再按 v0.3 重排。
SAVED = {"tune": (DATA / "eval" / "tune_v03" / "eval_tune_order_compare.txt",
                  {"A": "hybrid", "B": "hybrid_graph_rrf@v0.2", "C": "hybrid_kg_rrf@v0.2",
                   "D": "hybrid_dynamic_no_intent@v0.2"}),
         "test": (DATA / "eval" / "test_v1" / "eval_test.txt",
                  {"A": "hybrid", "B": "hybrid_graph_rrf", "C": "hybrid_kg_rrf", "D": "hybrid_dynamic_no_intent"})}
TEST_INTENT_LATENCY = DATA / "eval" / "test_v1" / "intent_latency.jsonl"
CACHE = DATA / "cache" / "stage4"
FLASH_RATES = {"prompt_cache_hit_tokens": 0.006, "prompt_cache_miss_tokens": 0.30, "completion_tokens": 1.20}


def load_questions(split, confirm_test):
    if split != "tune" and not confirm_test:
        raise SystemExit("--split test 或 all 必须显式加 --confirm-test。")
    if split == "all":
        raise SystemExit("阶段 4 只支持 tune 或 test，不支持 all。")
    rows = [row for row in read_jsonl(DATA / "testset" / "testset_v1.jsonl") if row["split"] == split]
    if split == "tune":
        rows += [row for row in read_jsonl(DATA / "testset" / "refusal_tune.jsonl") if row["split"] == "tune"]
    return rows


def order_v03(d_rows, hybrid_ids):
    """按 v0.3 重排 D 的已保存前 10（与 3F 事后计算同一方法）。

    在混合前 10 内的按混合名次排前面；不在混合前 10 的（名次未保存）保持原相对顺序排在后面；
    带 superseded_by 的旧条文按流程第 ⑥ 步仍放在最后。
    """
    position = {article_id: rank for rank, article_id in enumerate(hybrid_ids)}
    demoted = [row["id"] for row in d_rows if "superseded_by" in row]
    rest = [row["id"] for row in d_rows if "superseded_by" not in row]
    head = sorted((a for a in rest if a in position), key=position.__getitem__)
    return head + [a for a in rest if a not in position] + demoted


def load_saved_evidence(split):
    path, modes = SAVED[split]
    saved = {}
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            if not line.startswith('{"qid"'):
                continue
            row = json.loads(line)
            if split == "test" and row.get("type") is None:
                continue
            hybrid = [item["id"] for item in row[modes["A"]]["top"]]
            groups = {group: [item["id"] for item in row[mode]["top"]] for group, mode in modes.items() if group != "D"}
            groups["D"] = order_v03(row[modes["D"]]["top"], hybrid)
            saved[row["qid"]] = {"groups": groups, "d_seconds": row[modes["D"]]["seconds"]}
    return saved


def saved_retrieval(questions, saved, classifier, out_path):
    """读已保存证据：前 10 不重跑检索；R3 的余弦用同一 bge-m3 对问题编码后与第 1 条证据向量相乘。"""
    from src.retrieval.search import SearchEngine
    engine = SearchEngine()
    index = {article_id: i for i, article_id in enumerate(engine.ids)}
    rows = []
    for q in questions:
        top = saved[q["qid"]]["groups"]["D"]
        vector = engine.encoder.encode([q["question"]])[0]
        prediction = classifier.classify(q["question"])
        rows.append({"qid": q["qid"], "top10": top, "top1_cosine": float(engine.vectors[index[top[0]]] @ vector),
                     "retrieval_seconds": saved[q["qid"]]["d_seconds"], "observed_intent_seconds": None,
                     "intent": {"intents": sorted(prediction.intents), "out_of_scope": prediction.out_of_scope,
                                "source": prediction.source}, "evidence_source": "saved"})
    write_jsonl(out_path, rows)
    return {row["qid"]: row for row in rows}


def retrieve_all(questions, classifier, out_path):
    """在线检索（D − 意图 + v0.3 重排）与意图识别并行；记录检索耗时、第 1 名余弦、意图。"""
    from src.retrieval.dynamic import ALL_INTENTS_MODE, DynamicGraph
    from src.retrieval.intent import INTENTS
    from src.retrieval.search import SearchEngine, rrf
    engine = SearchEngine()
    graph = DynamicGraph.load(engine.documents)
    index = {article_id: i for i, article_id in enumerate(engine.ids)}
    rows = []
    with ThreadPoolExecutor(max_workers=1) as pool:
        for q in questions:
            started = time.perf_counter()
            future = pool.submit(classifier.classify, q["question"])
            ranks = engine.retrieval_ranks(q["question"])
            hybrid = rrf(*ranks)
            ranking = engine.dynamic_rrf(ranks, hybrid, graph, INTENTS, ALL_INTENTS_MODE)
            retrieval_seconds = time.perf_counter() - started
            try:
                prediction = future.result(timeout=max(0.0, INTENT_TIMEOUT - (time.perf_counter() - started)))
                intent = {"intents": sorted(prediction.intents), "out_of_scope": prediction.out_of_scope,
                          "source": prediction.source}
            except FutureTimeout:
                intent = {"intents": [], "out_of_scope": False, "source": "timeout"}
            observed_intent = time.perf_counter() - started
            top = [row["id"] for row in ranking[:10]]
            vector = engine.encoder.encode([q["question"]])[0]
            cosine = float(engine.vectors[index[top[0]]] @ vector)
            rows.append({"qid": q["qid"], "top10": top, "top1_cosine": cosine,
                         "retrieval_seconds": retrieval_seconds, "observed_intent_seconds": observed_intent,
                         "intent": intent})
    write_jsonl(out_path, rows)
    return {row["qid"]: row for row in rows}


def measure_intent_latency(questions, key):
    """对同一意图提示词重新发一次请求测真实延迟（结果不用，意图仍取缓存）。"""
    from src.retrieval.intent import IntentClassifier
    with tempfile.TemporaryDirectory() as tmp:
        fresh = IntentClassifier(CachedCalls(DeepSeek(key), Path(tmp)))
        out = {}
        for q in questions:
            started = time.perf_counter()
            fresh.classify(q["question"])
            out[q["qid"]] = time.perf_counter() - started
        return out, call_summary(fresh.calls)


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")


def percentile(values, q):
    return float(np.percentile(values, q)) if values else None


def legal(ids, evidence, corpus):
    return [i for i in ids if i in evidence and corpus.citable(i)]


def citation_stats(records, corpus, field):
    total = ok = support = 0
    for r in records:
        ids = r["answer"][field]
        total += len(ids)
        ok += len(legal(ids, set(r["evidence"]), corpus))
        support += len(set(ids) & set(r["gold"]))
    return total, ok, support


def superseded_citations(record, relgraph):
    """引用了被证据中另一条新法取代的旧条文的次数（旧法误引）。"""
    evidence = set(record["evidence"])
    old = {dst for src, dst, kind in relgraph.relations if kind == "SUPERSEDES" and src in evidence and dst in evidence}
    return len(old & set(record["answer"]["final_citations"]))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=("tune", "test", "all"), default="tune")
    parser.add_argument("--confirm-test", action="store_true")
    parser.add_argument("--tag", default="run1", help="输出子目录名，便于记录提示词迭代")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--configs", default="A/F,B/F,C/F,D/F,D/G")
    parser.add_argument("--no-grade", action="store_true")
    parser.add_argument("--measure-intent-latency", action="store_true")
    parser.add_argument("--offline", action="store_true", help="只用缓存，不发新请求")
    parser.add_argument("--check-evidence", action="store_true",
                        help="只在 tune 上比较“读已保存证据”与在线检索两条路径，不生成")
    args = parser.parse_args()
    questions = load_questions(args.split, args.confirm_test)
    key = os.getenv("DEEPSEEK_API_KEY")
    out = DATA / "eval" / ("tune_stage4" if args.split == "tune" else "test_stage4") / args.tag
    out.mkdir(parents=True, exist_ok=True)

    from src.retrieval.intent import IntentClassifier
    classifier = IntentClassifier(cache_only=args.offline or args.split == "test")
    saved = load_saved_evidence(args.split)
    if args.check_evidence:
        if args.split != "tune":
            raise SystemExit("--check-evidence 只用于 tune。")
        check_evidence(questions, saved, classifier, out)
        return
    if args.split == "tune":
        retrieval = retrieve_all(questions, classifier, out / "retrieval.jsonl")
    else:
        retrieval = saved_retrieval(questions, saved, classifier, out / "retrieval.jsonl")
    mismatch = [q for q in saved if q in retrieval and saved[q]["groups"]["D"] != retrieval[q]["top10"]]
    corpus = Corpus()
    relgraph = RelationGraph(corpus)
    client = StreamClient(key, CACHE / "generation", allow_network=not args.offline)
    grader = CachedCalls(DeepSeek(key), CACHE / "grader", model=GRADER_MODEL, allow_network=not args.offline)

    configs = [tuple(c.split("/")) for c in args.configs.split(",")]
    jobs = []
    for q in questions:
        answerable = bool(q.get("gold_articles"))
        for group, ctx in configs:
            if not answerable and group != "D":
                continue
            evidence = (retrieval[q["qid"]]["top10"] if group == "D" or q["qid"] not in saved
                        else saved[q["qid"]]["groups"][group])
            jobs.append((q, group, ctx, evidence))

    def run(job):
        q, group, ctx, evidence = job
        lines = relgraph.summary_lines(evidence, numbered=True) if ctx == "G" else None
        intents = retrieval[q["qid"]]["intent"]["intents"]
        answer = generate_answer(q["question"], intents, evidence, corpus, client, relation_lines=lines)
        record = {"qid": q["qid"], "type": q["type"], "group": group, "context": ctx, "evidence": evidence,
                  "gold": q.get("gold_articles", []), "relation_lines": lines, "answer": answer}
        if q.get("answer_points") and not args.no_grade:
            grades, call = grade_answer(q["question"], q["answer_points"], answer["final_text"], grader)
            record["grade"] = grades
            record["grade_call"] = {k: call.get(k) for k in ("hit", "attempts", "failure", "usage", "date",
                                                               "response_model", "generation_attempts")}
        return record

    records, errors = [], []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for job, future in [(job, pool.submit(run, job)) for job in jobs]:
            try:
                records.append(future.result())
            except BillingBlocked:
                errors.append((job[0]["qid"], job[1], job[2], "HTTP 402"))
            except Exception as error:  # 记录后继续，交付时报告
                errors.append((job[0]["qid"], job[1], job[2], repr(error)))
    write_jsonl(out / "answers.jsonl", records)

    latency, intent_api = None, None
    if args.split == "test" and TEST_INTENT_LATENCY.exists():
        latency = {row["qid"]: row["seconds"] for row in read_jsonl(TEST_INTENT_LATENCY)}  # 3D 实测，不重测
    elif args.measure_intent_latency:
        latency, intent_api = measure_intent_latency(questions, key)
    summary = summarize(questions, retrieval, records, corpus, relgraph, latency)
    summary.update({"errors": errors, "retrieval_mismatch_vs_saved": mismatch,
                    "api": {"generation": api_usage(client.records), "grader": call_summary(grader_calls(records)),
                            "intent_classifier": call_summary(classifier.calls), "intent_latency_probe": intent_api}})
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.split == "test":
        write_human_review(questions, records, out.parent / "human_review.md", corpus)
    print(json.dumps({k: v for k, v in summary.items() if k != "per_question"}, ensure_ascii=False, indent=2))


def write_human_review(questions, records, path, corpus=None, seed=42, count=20):
    """测试集人工复核材料：固定种子抽可答题，列问题、要点、D/F 回答和评分模型逐要点判定。"""
    import random
    answerable = sorted(q["qid"] for q in questions if q.get("gold_articles"))
    chosen = sorted(random.Random(seed).sample(answerable, count))
    by_q = {q["qid"]: q for q in questions}
    by_key = {(r["qid"], r["group"], r["context"]): r for r in records}
    lines = ["# 阶段 4C 测试集人工复核材料", "",
             f"随机抽取 {count} 道可答题（`random.Random({seed}).sample`，从按题号排序的 {len(answerable)} 道可答题中抽），"
             "回答为系统默认配置 D 证据 + F 上下文（核对后的最终回答）。",
             "请在每个要点后的“人工判定”栏填写 覆盖 / 未覆盖，必要时写理由。", ""]
    for qid in chosen:
        q, r = by_q[qid], by_key.get((qid, "D", "F"))
        lines += [f"## {qid}（{q['type']}）", "", f"**问题**：{q['question']}", ""]
        if r is None:
            lines += ["（该题没有 D/F 回答记录）", ""]
            continue
        lines += ["**证据（[n] → 法条）**：" + "；".join(f"[{i}] {a}" + (f" {corpus.cite(a)}" if corpus else "") for i, a in enumerate(r["evidence"], 1)), "",
                  "**D/F 回答**：", "", *[f"> {line}" if line else ">" for line in r["answer"]["final_text"].splitlines()], "",
                  "| # | 答案要点 | 评分模型 | 评分依据句 | 人工判定 |", "|---|---|---|---|---|"]
        grades = r.get("grade") or [None] * len(q["answer_points"])
        for i, (point, grade) in enumerate(zip(q["answer_points"], grades), 1):
            verdict = "—" if grade is None else ("覆盖" if grade["covered"] else "未覆盖")
            evidence = "" if grade is None else grade["evidence"].replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {i} | {point.replace('|', '/')} | {verdict} | {evidence} |  |")
        lines.append("")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def check_evidence(questions, saved, classifier, out):
    """调参集一致性校验：读已保存证据路径（D 按 v0.3 事后重排、余弦另算）vs 在线检索路径。"""
    answerable_tune = [q for q in questions if q["qid"] in saved]
    live = retrieve_all(answerable_tune, classifier, out / "retrieval_live.jsonl")
    offline = saved_retrieval(answerable_tune, saved, classifier, out / "retrieval_saved.jsonl")
    rows = []
    for q in answerable_tune:
        a, b = live[q["qid"]], offline[q["qid"]]
        rows.append({"qid": q["qid"], "same_set": set(a["top10"]) == set(b["top10"]),
                     "same_order": a["top10"] == b["top10"], "same_top1": a["top10"][0] == b["top10"][0],
                     "cosine_live": a["top1_cosine"], "cosine_saved": b["top1_cosine"],
                     "cosine_diff": abs(a["top1_cosine"] - b["top1_cosine"]),
                     "first_difference": next((i + 1 for i, (x, y) in enumerate(zip(a["top10"], b["top10"])) if x != y), None),
                     "live": a["top10"], "saved": b["top10"]})
    report = {"questions": len(rows), "same_set": sum(r["same_set"] for r in rows),
              "same_order": sum(r["same_order"] for r in rows), "same_top1": sum(r["same_top1"] for r in rows),
              "max_cosine_diff": max(r["cosine_diff"] for r in rows), "rows": rows}
    (out / "check_evidence.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "rows"}, ensure_ascii=False))
    for r in rows:
        if not r["same_order"]:
            print(r["qid"], "首个不同位置", r["first_difference"], r["live"], r["saved"])


def grader_calls(records):
    return [{**{k: v for k, v in r["grade_call"].items() if v is not None},
             "usage": r["grade_call"].get("usage") or {}} for r in records if "grade_call" in r]


def api_usage(records):
    usage = {}
    for r in records:
        for k, v in (r["usage"] or {}).items():
            if isinstance(v, (int, float)):
                usage[k] = usage.get(k, 0) + v
    new = {}
    for r in records:
        if not r["hit"]:
            for k, v in (r["usage"] or {}).items():
                if isinstance(v, (int, float)):
                    new[k] = new.get(k, 0) + v
    cost = lambda u: round(sum(u.get(k, 0) * rate for k, rate in FLASH_RATES.items()) / 1e6, 6)
    return {"calls": len(records), "cache_hits": sum(r["hit"] for r in records), "usage": usage, "new_usage": new,
            "estimated_peak_usd": cost(usage), "estimated_new_peak_usd": cost(new)}


def summarize(questions, retrieval, records, corpus, relgraph, intent_latency):
    by_q = {q["qid"]: q for q in questions}
    answerable = [q["qid"] for q in questions if q.get("gold_articles")]
    insufficient = [q["qid"] for q in questions if not q.get("gold_articles")]
    configs = sorted({(r["group"], r["context"]) for r in records})
    table = {}
    for group, ctx in configs:
        rs = [r for r in records if (r["group"], r["context"]) == (group, ctx) and r["qid"] in answerable]
        graded = [r for r in rs if r.get("grade")]
        coverage = mean(sum(p["covered"] for p in r["grade"]) / len(r["grade"]) for r in graded) if graded else None
        t0, ok0, sup0 = citation_stats(rs, corpus, "raw_citations")
        t1, ok1, _ = citation_stats(rs, corpus, "final_citations")
        by_type = {}
        for kind in ("single", "cross", "procedure"):
            sub = [r for r in graded if by_q[r["qid"]]["type"] == kind]
            if sub:
                by_type[kind] = mean(sum(p["covered"] for p in r["grade"]) / len(r["grade"]) for r in sub)
        table[f"{group}/{ctx}"] = {
            "answers": len(rs), "graded": len(graded), "coverage": coverage, "coverage_by_type": by_type,
            "citations_raw": t0, "legal_rate_raw": ok0 / t0 if t0 else None,
            "citations_final": t1, "legal_rate_final": ok1 / t1 if t1 else None,
            "support_rate_raw": sup0 / t0 if t0 else None,
            "no_citation_answers": sum(not r["answer"]["raw_citations"] for r in rs),
            "regenerated": sum(r["answer"]["regenerated"] for r in rs),
            "failed": sum(r["answer"]["failed"] for r in rs),
            "generation_refusals": sum(r["answer"]["refused"] for r in rs),
            "generation_refusals_old_rule": sum(r["answer"]["refused_old_rule"] for r in rs),
            "generation_refusals_no_citation_rule": sum(r["answer"]["refused_no_citation_rule"] for r in rs),
            "partial_answers": sum(r["answer"]["answer_kind"] == "partial" for r in rs),
            "coverage_by_ref_edge": {
                name: mean(sum(p["covered"] for p in r["grade"]) / len(r["grade"]) for r in sub)
                for name, value in (("有引用边", True), ("无引用边", False), ("引用不适用", None))
                if (sub := [r for r in graded if by_q[r["qid"]].get("has_ref_edge") is value])},
            "superseded_citations": sum(superseded_citations(r, relgraph) for r in rs),
        }
    cos = [retrieval[q]["top1_cosine"] for q in answerable]
    # 本次运行数据上的分位数只作记录；R3 一律用冻结的 TAU。
    taus = {"frozen": TAU, "run_p5": float(np.quantile(cos, 0.05)), "run_p10": float(np.quantile(cos, 0.10))}
    refusal = {}
    for ctx in sorted({c for _, c in configs if _ == "D"}):
        kinds = {r["qid"]: r["answer"]["answer_kind"] for r in records if r["group"] == "D" and r["context"] == ctx}
        d_records = [r for r in records if r["group"] == "D" and r["context"] == ctx]
        refused = {"new": {q: k == "refusal" for q, k in kinds.items()},
                   "old": {r["qid"]: r["answer"]["refused_old_rule"] for r in d_records},
                   "nocite": {r["qid"]: r["answer"]["refused_no_citation_rule"] for r in d_records}}
        strategies = {f"{s}{suffix}": (s, tau, rule) for s, tau in (("R1", None), ("R2", None), ("R3", TAU))
                      for suffix, rule in (("", "new"), ("@开头匹配", "old"), ("@无引用", "nocite"))}
        for name, (strategy, tau, rule) in strategies.items():
            gen = refused[rule]
            decide = lambda q: final_refused(strategy, retrieval[q]["intent"]["out_of_scope"],
                                             retrieval[q]["top1_cosine"], gen.get(q, False), tau)
            pre = lambda q: pre_refuse(strategy, retrieval[q]["intent"]["out_of_scope"], retrieval[q]["top1_cosine"], tau)
            acc = sum(decide(q) for q in insufficient) / len(insufficient)
            false = sum(decide(q) for q in answerable) / len(answerable)
            refusal[f"D/{ctx}/{name}"] = {
                "tau": tau, "refusal_accuracy": acc, "false_refusal": false, "score": acc - false,
                "refused_insufficient": [q for q in insufficient if decide(q)],
                "refused_answerable": [q for q in answerable if decide(q)],
                "pre_refused": [q for q in answerable + insufficient if pre(q)],
                "partial_answerable": [q for q in answerable if kinds.get(q) == "partial"],
                "partial_insufficient": [q for q in insufficient if kinds.get(q) == "partial"]}
    latency = None
    if intent_latency:
        latency = {}
        for ctx in sorted({c for g, c in configs if g == "D"}):
            gen = {r["qid"]: r["answer"] for r in records if r["group"] == "D" and r["context"] == ctx}
            paths = {"R3": ([], []), "R2": ([], [])}
            intent_only = []
            for qid, row in retrieval.items():
                if qid not in gen:
                    continue
                a = gen[qid]
                intent_seconds = min(intent_latency[qid], INTENT_TIMEOUT)
                intent_only.append(intent_latency[qid])
                # R3：门控要等意图结果（与检索并行）；门控拒答的题不生成。
                ready = max(row["retrieval_seconds"], intent_seconds)
                if pre_refuse("R3", row["intent"]["out_of_scope"], row["top1_cosine"], TAU):
                    paths["R3"][0].append(ready)
                    paths["R3"][1].append(ready)
                else:
                    paths["R3"][0].append(ready + (a["first_sentence_seconds"] or a["generation_seconds"]))
                    paths["R3"][1].append(ready + a["generation_seconds"])
                # R2：不做前置门控，检索完成即生成，意图只在后台供组织回答使用（此处不等待）。
                paths["R2"][0].append(row["retrieval_seconds"] + (a["first_sentence_seconds"] or a["generation_seconds"]))
                paths["R2"][1].append(row["retrieval_seconds"] + a["generation_seconds"])
            for name, (first, total) in paths.items():
                latency[f"D/{ctx}/{name}"] = {
                    "questions": len(first), "first_p50": percentile(first, 50), "first_p90": percentile(first, 90),
                    "total_p50": percentile(total, 50), "total_p90": percentile(total, 90)}
            latency[f"D/{ctx}/components"] = {
                "intent_p50": percentile(intent_only, 50), "intent_p90": percentile(intent_only, 90),
                "intent_over_timeout": sum(v > INTENT_TIMEOUT for v in intent_only),
                "retrieval_p50": percentile([r["retrieval_seconds"] for r in retrieval.values()], 50),
                "retrieval_p90": percentile([r["retrieval_seconds"] for r in retrieval.values()], 90),
                "generation_first_p50": percentile([a["first_sentence_seconds"] or a["generation_seconds"] for a in gen.values()], 50),
                "generation_total_p50": percentile([a["generation_seconds"] for a in gen.values()], 50),
                "per_question_intent_seconds": intent_latency}
    return {"configs": table, "taus": taus, "top1_cosine_answerable": sorted(cos),
            "top1_cosine_insufficient": {q: retrieval[q]["top1_cosine"] for q in insufficient},
            "refusal": refusal, "latency": latency,
            "intent_out_of_scope": {q: retrieval[q]["intent"]["out_of_scope"] for q in retrieval}}


if __name__ == "__main__":
    main()
