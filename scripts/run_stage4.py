"""阶段 4A：生成、引用核对、拒答门控与要点评分（设计 docs/生成与拒答设计.md v0.1）。

默认只跑调参集（split=tune 的 30 题 + data/testset/refusal_tune.jsonl 的 15 题）。
--split test 必须显式加 --confirm-test。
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
GROUPS = {"A": "hybrid", "B": "hybrid_graph_rrf@v0.3", "C": "hybrid_kg_rrf@v0.3",
          "D": "hybrid_dynamic_no_intent@v0.3"}
SAVED = DATA / "eval" / "tune_v03" / "eval_tune_order_compare.txt"
CACHE = DATA / "cache" / "stage4"
FLASH_RATES = {"prompt_cache_hit_tokens": 0.006, "prompt_cache_miss_tokens": 0.30, "completion_tokens": 1.20}


def load_questions(split, confirm_test):
    if split != "tune" and not confirm_test:
        raise SystemExit("--split test 或 all 必须显式加 --confirm-test。")
    rows = [row for row in read_jsonl(DATA / "testset" / "testset_v1.jsonl") if split == "all" or row["split"] == split]
    if split in ("tune", "all"):
        rows += [row for row in read_jsonl(DATA / "testset" / "refusal_tune.jsonl") if row["split"] == "tune"]
    return rows


def load_saved_evidence():
    saved = {}
    with open(SAVED, encoding="utf-8") as stream:
        for line in stream:
            if line.startswith('{"qid"'):
                row = json.loads(line)
                saved[row["qid"]] = {group: [item["id"] for item in row[mode]["top"]] for group, mode in GROUPS.items()}
    return saved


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
    args = parser.parse_args()
    questions = load_questions(args.split, args.confirm_test)
    if args.split != "tune":
        raise SystemExit("本阶段只允许 tune；测试集需总指挥另行批准。")
    key = os.getenv("DEEPSEEK_API_KEY")
    out = DATA / "eval" / "tune_stage4" / args.tag
    out.mkdir(parents=True, exist_ok=True)

    from src.retrieval.intent import IntentClassifier
    classifier = IntentClassifier(cache_only=args.offline)
    retrieval = retrieve_all(questions, classifier, out / "retrieval.jsonl")
    saved = load_saved_evidence()
    mismatch = [q for q in saved if q in retrieval and saved[q]["D"] != retrieval[q]["top10"]]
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
            evidence = retrieval[q["qid"]]["top10"] if group == "D" or q["qid"] not in saved else saved[q["qid"]][group]
            jobs.append((q, group, ctx, evidence))

    def run(job):
        q, group, ctx, evidence = job
        lines = relgraph.summary_lines(evidence) if ctx == "G" else None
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
    if args.measure_intent_latency:
        latency, intent_api = measure_intent_latency(questions, key)
    summary = summarize(questions, retrieval, records, corpus, relgraph, latency)
    summary.update({"errors": errors, "retrieval_mismatch_vs_saved": mismatch,
                    "api": {"generation": api_usage(client.records), "grader": call_summary(grader_calls(records)),
                            "intent_classifier": call_summary(classifier.calls), "intent_latency_probe": intent_api}})
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "per_question"}, ensure_ascii=False, indent=2))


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
            "superseded_citations": sum(superseded_citations(r, relgraph) for r in rs),
        }
    cos = [retrieval[q]["top1_cosine"] for q in answerable]
    taus = {"p5": float(np.quantile(cos, 0.05)), "p10": float(np.quantile(cos, 0.10))}
    refusal = {}
    for ctx in sorted({c for _, c in configs if _ == "D"}):
        gen = {r["qid"]: r["answer"]["refused"] for r in records if r["group"] == "D" and r["context"] == ctx}
        strategies = {"R1": None, "R2": None, "R3@p5": taus["p5"], "R3@p10": taus["p10"]}
        for name, tau in strategies.items():
            strategy = name.split("@")[0]
            decide = lambda q: final_refused(strategy, retrieval[q]["intent"]["out_of_scope"],
                                             retrieval[q]["top1_cosine"], gen.get(q, False), tau)
            pre = lambda q: pre_refuse(strategy, retrieval[q]["intent"]["out_of_scope"], retrieval[q]["top1_cosine"], tau)
            acc = sum(decide(q) for q in insufficient) / len(insufficient)
            false = sum(decide(q) for q in answerable) / len(answerable)
            refusal[f"D/{ctx}/{name}"] = {
                "tau": tau, "refusal_accuracy": acc, "false_refusal": false, "score": acc - false,
                "refused_insufficient": [q for q in insufficient if decide(q)],
                "refused_answerable": [q for q in answerable if decide(q)],
                "pre_refused": [q for q in answerable + insufficient if pre(q)]}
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
                if pre_refuse("R3", row["intent"]["out_of_scope"], row["top1_cosine"], taus["p5"]):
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
