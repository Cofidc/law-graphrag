import argparse
import json
import sys
from contextlib import nullcontext
from pathlib import Path
from statistics import mean
from time import perf_counter

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.retrieval.corpus import read_jsonl
from src.retrieval.dynamic import (
    ALL_INTENTS_MODE, BUDGET, BUDGET_OPTIONS, DEGREE_CAP, DEGREE_OPTIONS, DYNAMIC_MODE, DYNAMIC_MODES,
    DynamicGraph, ORACLE_MODE,
)
from src.retrieval.graph import DATA, connect_graph
from src.retrieval.intent import INTENTS, IntentClassifier
from src.retrieval.kg import KG_RRF_MODE
from src.retrieval.reranker import WEIGHTS_BY_PRECISION
from src.retrieval.search import (
    EXPAND_MODES, FUSION_MODES, GRAPH_RRF_MODE, MODES, RERANK_MODES, SearchEngine,
    add_search_options, rrf, validate_search_options,
)

GROUPS = (
    ("全部", lambda row: True),
    ("有引用边", lambda row: row["has_ref_edge"] is True),
    ("无引用边", lambda row: row["has_ref_edge"] is False),
)
DIAGNOSTICS = {"d1": RERANK_MODES, "d2": FUSION_MODES, "d3": ("hybrid", GRAPH_RRF_MODE),
               "kg_compare": ("hybrid", GRAPH_RRF_MODE, KG_RRF_MODE),
               "dynamic_compare": ("hybrid", GRAPH_RRF_MODE, KG_RRF_MODE, *DYNAMIC_MODES)}
FORMAL_MODES = DIAGNOSTICS["dynamic_compare"]
SWEEPS = {
    "dynamic_tune": {f"{DYNAMIC_MODE}@{cap}": (DYNAMIC_MODE, cap, BUDGET, None) for cap in DEGREE_OPTIONS},
    "dynamic_budget_tune": {f"{DYNAMIC_MODE}@M{m}": (DYNAMIC_MODE, DEGREE_CAP, m, None) for m in BUDGET_OPTIONS},
}
FORMAL_GROUPS = (*GROUPS, *((kind, lambda row, kind=kind: row["type"] == kind)
                             for kind in ("single", "cross", "procedure", "insufficient")),
                 ("引用不适用", lambda row: row["has_ref_edge"] is None))


def ranking_quality(results, gold_articles):
    gold = set(gold_articles)
    if not gold:
        return {"recall5": None, "mrr": None}
    ids = [result["id"] for result in results[:10]]
    first = next((rank for rank, article_id in enumerate(ids, 1) if article_id in gold), None)
    return {"recall5": len(gold.intersection(ids[:5])) / len(gold), "mrr": 1 / first if first else 0.0}


def recall_at_k(results, gold_articles, k):
    gold = set(gold_articles)
    hits = sorted(gold.intersection(result["id"] for result in results[:k]))
    return {"recall": len(hits) / len(gold) if gold else None, "hits": hits}


def average(values):
    return mean(values) if values else None


def require_split_confirmation(split, confirm_test):
    if split in ("test", "all") and not confirm_test:
        raise ValueError("--split test 或 all 必须显式加 --confirm-test。")


def select_split(rows, split="tune", confirm_test=False):
    require_split_confirmation(split, confirm_test)
    if rows and all("split" not in row for row in rows):
        if split != "tune":
            raise ValueError("历史评测集没有 split 字段，仅支持默认入口。")
        return rows
    if any(row.get("split") not in ("tune", "test") for row in rows):
        raise ValueError("评测集含无效或缺失的 split 字段。")
    return [row for row in rows if split == "all" or row["split"] == split]


def intent_metrics(details):
    pairs = [(set(row["intents"]), set(row["intent_prediction"]["intents"]))
             for row in details if "intent_prediction" in row]
    if not pairs:
        return None
    result = {}
    for intent in sorted(INTENTS):
        tp = sum(intent in gold and intent in predicted for gold, predicted in pairs)
        predicted = sum(intent in values for _, values in pairs)
        support = sum(intent in values for values, _ in pairs)
        result[intent] = {"tp": tp, "predicted": predicted, "support": support,
                          "precision": tp / predicted if predicted else None,
                          "recall": tp / support if support else None}
    exact = sum(gold == predicted for gold, predicted in pairs)
    insufficient = [row for row in details if row["type"] == "insufficient" and "intent_prediction" in row]
    outside = sum(row["intent_prediction"]["out_of_scope"] for row in insufficient)
    return {"classes": result, "questions": len(pairs), "exact": exact, "exact_rate": exact / len(pairs),
            "insufficient": len(insufficient), "insufficient_out_of_scope": outside,
            "insufficient_rate": outside / len(insufficient) if insufficient else None,
            "other_out_of_scope": sum(row["intent_prediction"]["out_of_scope"] for row in details
                                      if row["type"] != "insufficient" and "intent_prediction" in row)}


def formal_options(modes, order_compare=False):
    """order=None 用各模式默认（v0.3：动态模式按混合名次重排前 K，B、C 不重排）；对比时每个图模式拆成两份。"""
    options = {}
    for mode in dict.fromkeys((GRAPH_RRF_MODE, *modes)):
        if order_compare and mode != "hybrid":
            options[f"{mode}@v0.2"] = (mode, DEGREE_CAP, BUDGET, False)
            options[f"{mode}@v0.3"] = (mode, DEGREE_CAP, BUDGET, True)
        else:
            options[mode] = (mode, DEGREE_CAP, BUDGET, None)
    return options


def evaluate_formal(questions, engine, driver, graph, classifier, *, modes=FORMAL_MODES, sweep=None,
                    order_compare=False):
    options = SWEEPS[sweep] if sweep else formal_options(modes, order_compare)
    baseline = f"{GRAPH_RRF_MODE}@v0.2" if order_compare else GRAPH_RRF_MODE
    details = []
    for question in questions:
        gold = question["gold_articles"]
        query = question["question"]
        started = perf_counter()
        ranks = engine.retrieval_ranks(query)
        hybrid = rrf(*ranks)
        hybrid_seconds = perf_counter() - started
        row = {field: question[field] for field in ("qid", "type", "intents", "has_ref_edge", "gold_articles")}
        prediction, intent_seconds = None, 0.0
        if classifier is not None:
            started = perf_counter()
            prediction = classifier.classify(query)
            intent_seconds = perf_counter() - started
            row["intent_prediction"] = {"intents": sorted(prediction.intents), "out_of_scope": prediction.out_of_scope,
                                        "source": prediction.source, "seconds": intent_seconds}
        for name, (mode, cap, budget, order) in options.items():
            started = perf_counter()
            elapsed_intent = 0.0
            if mode == GRAPH_RRF_MODE:
                ranking = engine.graph_rrf(ranks, hybrid, driver, 60, 5, hybrid_order=bool(order))
            elif mode == KG_RRF_MODE:
                ranking = engine.kg_rrf(ranks, hybrid, driver, 60, hybrid_order=bool(order))
            elif mode in DYNAMIC_MODES:
                if mode == ORACLE_MODE:
                    intents = frozenset(question["intents"])
                elif mode == ALL_INTENTS_MODE:
                    intents = INTENTS
                else:
                    intents = prediction.intents
                    elapsed_intent = intent_seconds
                ranking = engine.dynamic_rrf(ranks, hybrid, graph, intents, mode, degree_cap=cap, budget=budget,
                                             hybrid_order=order is not False)
            else:
                ranking = hybrid
            seconds = hybrid_seconds + (perf_counter() - started) + elapsed_intent
            measured = {**recall_at_k(ranking, gold, 10), **ranking_quality(ranking, gold), "seconds": seconds,
                        "third": sum("expansions" in result for result in ranking)}
            if not sweep:
                measured["top"] = ranking[:10]
            row[name] = measured
        if not sweep:
            baseline_hits = set(row[baseline]["hits"])
            for mode in options:
                hits = set(row[mode]["hits"])
                row[mode]["recovered"] = sorted(hits - baseline_hits)
                row[mode]["lost"] = sorted(baseline_hits - hits)
        details.append(row)
    reported = options if sweep or order_compare else modes
    summary = {}
    for group, includes in FORMAL_GROUPS:
        group_rows = [row for row in details if includes(row)]
        summary[group] = {"query_count": len(group_rows), "modes": {}}
        for mode in reported:
            results = [row[mode] for row in group_rows]
            recalls = [result["recall"] for result in results if result["recall"] is not None]
            summary[group]["modes"][mode] = {
                "questions": len(recalls), "recall": average(recalls),
                "recall5": average([r["recall5"] for r in results if r["recall5"] is not None]),
                "mrr": average([r["mrr"] for r in results if r["mrr"] is not None]),
                "seconds": average([result["seconds"] for result in results]),
                "third": average([result["third"] for result in results]),
            }
    return {"details": details, "summary": summary, "intent": intent_metrics(details),
            "api": classifier.summary() if classifier is not None else None}


def print_formal(report):
    for row in report["details"]:
        print(json.dumps(row, ensure_ascii=False))
    print(json.dumps({key: value for key, value in report.items() if key != "details"}, ensure_ascii=False))
    modes = list(report["summary"]["全部"]["modes"])
    print("| 题组 / 指标 | " + " | ".join(modes) + " |")
    print("| --- | " + " | ".join("---" for _ in modes) + " |")
    for group, data in report["summary"].items():
        for metric, label in (("recall", "Recall@10"), ("recall5", "Recall@5"), ("mrr", "MRR@10"),
                              ("seconds", "秒/题"), ("third", "第三路长度"),
                              ("questions", "计入 Recall")):
            values = [data["modes"][mode][metric] for mode in modes]
            print(f"| {group} · {label} | " + " | ".join(
                "—" if value is None else (str(value) if metric == "questions" else f"{value:.4f}")
                for value in values
            ) + " |")


def evaluate(testset, modes, k, engine, driver=None, rrf_k=60, decay=0.5, pool=30, seeds=5):
    compare_rerank = any(mode in RERANK_MODES for mode in modes)
    baseline_mode = "hybrid_rerank" if compare_rerank else "hybrid"
    if any(mode in FUSION_MODES for mode in modes):
        baseline_mode = FUSION_MODES[0]
    needs_graph_ranks = any(mode in modes for mode in (GRAPH_RRF_MODE, KG_RRF_MODE))
    run_modes = tuple(dict.fromkeys((baseline_mode, *modes)))
    details = []
    for question in testset:
        gold = question["gold_articles"]
        query = question["question"]
        started = perf_counter()
        if needs_graph_ranks:
            ranks = engine.retrieval_ranks(query)
            results = rrf(*ranks, rrf_k)
        else:
            results = engine.hybrid(query, rrf_k)
        hybrid_seconds = perf_counter() - started
        row = {field: question[field] for field in ("qid", "question", "gold_articles")}
        row["has_ref_edge"] = question.get("has_ref_edge")
        measured = {}
        for mode in run_modes:
            started = perf_counter()
            if mode == GRAPH_RRF_MODE:
                ranking = candidates = engine.graph_rrf(ranks, results, driver, rrf_k, seeds)
            elif mode == KG_RRF_MODE:
                ranking = candidates = engine.kg_rrf(ranks, results, driver, rrf_k)
            else:
                ranking, candidates = engine.rank_candidates(
                    query, results, mode, driver, decay, pool, seeds, rrf_k=rrf_k
                )
            top = ranking[:k]
            seconds = hybrid_seconds + (perf_counter() - started)
            measured[mode] = {
                **recall_at_k(top, gold, k),
                "candidate_pool": recall_at_k(candidates, gold, len(candidates)),
                "candidate_count": len(candidates),
                "seconds": seconds,
            }
        baseline_hits = set(measured[baseline_mode]["hits"])
        for mode in modes:
            row[mode] = measured[mode]
            if mode != baseline_mode:
                hits = set(row[mode]["hits"])
                row[mode]["recovered"] = sorted(hits - baseline_hits)
                row[mode]["lost"] = sorted(baseline_hits - hits)
            if mode == KG_RRF_MODE and GRAPH_RRF_MODE in measured:
                old_hits, new_hits = set(measured[GRAPH_RRF_MODE]["hits"]), set(row[mode]["hits"])
                row[mode]["vs_graph_rrf"] = {"recovered": sorted(new_hits - old_hits),
                                             "lost": sorted(old_hits - new_hits)}
        if compare_rerank or needs_graph_ranks or baseline_mode in FUSION_MODES:
            row["comparison_baseline"] = baseline_mode
        if not compare_rerank and "hybrid_expand" in modes:
            row["recovered"] = row["hybrid_expand"]["recovered"]
            row["lost"] = row["hybrid_expand"]["lost"]
        details.append(row)

    summary = {}
    for group, includes in GROUPS:
        rows = [row for row in details if includes(row)]
        summary[group] = {}
        for mode in modes:
            values = [row[mode] for row in rows if row[mode]["recall"] is not None]
            summary[group][mode] = {
                "questions": len(values),
                "recall": average([value["recall"] for value in values]),
                "pool_recall": average([value["candidate_pool"]["recall"] for value in values]),
                "seconds": average([row[mode]["seconds"] for row in rows]),
            }
    return details, summary


def main():
    parser = argparse.ArgumentParser(description="计算逐题以及宏平均法条 Recall@K")
    parser.add_argument("--testset", type=Path, default=DATA / "testset" / "testset_v1.jsonl")
    parser.add_argument("--mode", choices=(*MODES, GRAPH_RRF_MODE, KG_RRF_MODE, "all", *DIAGNOSTICS,
                                           *DYNAMIC_MODES, *SWEEPS))
    parser.add_argument("--split", choices=("tune", "test", "all"), default="tune")
    parser.add_argument("--confirm-test", action="store_true")
    parser.add_argument("--cache-only-intent", action="store_true", help="意图识别只读缓存，缺失时走关键词兜底")
    parser.add_argument("--order-compare", action="store_true",
                        help="每个图模式同时输出不重排（@v0.2）与按混合名次重排前 K（@v0.3）两份结果")
    parser.add_argument(
        "--precision", choices=WEIGHTS_BY_PRECISION, default="int8", help="D1、D2 的重排权重精度"
    )
    add_search_options(parser)
    args = parser.parse_args()
    validate_search_options(parser, args)
    if args.precision != "int8" and args.mode not in ("d1", "d2"):
        parser.error("--precision fp16 仅用于 D1、D2。")

    try:
        require_split_confirmation(args.split, args.confirm_test)
        testset = select_split(read_jsonl(args.testset), args.split, args.confirm_test)
    except ValueError as error:
        parser.error(str(error))
    if not testset:
        parser.error("测试集不能为空。")
    formal = "split" in testset[0]
    args.mode = args.mode or ("dynamic_compare" if formal else "all")
    for row in testset:
        if (
            not isinstance(row.get("qid"), str)
            or not isinstance(row.get("question"), str)
            or not row["question"].strip()
            or not isinstance(row.get("gold_articles"), list)
            or not all(isinstance(article_id, str) for article_id in row["gold_articles"])
            or (row.get("has_ref_edge") is not None and type(row["has_ref_edge"]) is not bool)
        ):
            parser.error(f"测试集记录格式无效，qid={row.get('qid')!r}。")
        if formal and (
            row.get("type") not in ("single", "cross", "procedure", "insufficient")
            or not isinstance(row.get("intents"), list)
            or any(not isinstance(value, str) or value not in INTENTS for value in row["intents"])
            or bool(row["gold_articles"]) == (row["type"] == "insufficient")
            or "has_ref_edge" not in row
        ):
            parser.error(f"评测记录缺少有效的题型、意图或标准法条，qid={row.get('qid')!r}。")

    modes = ((FORMAL_MODES if formal else MODES) if args.mode == "all"
             else DIAGNOSTICS.get(args.mode, (args.mode,)))
    sweep = args.mode if args.mode in SWEEPS else None
    dynamic_request = sweep or any(mode in DYNAMIC_MODES for mode in modes)
    if dynamic_request and not formal:
        parser.error("动态图评估需要带 split、type 和 intents 的评测集。")
    if sweep and args.split != "tune":
        parser.error("参数比较只能使用 tune。")
    if formal and (sweep or all(mode in FORMAL_MODES for mode in modes)):
        if (args.k, args.rrf_k, args.seeds) != (10, 60, 5):
            parser.error("阶段 3 评测固定 -k 10、--rrf-k 60、--seeds 5。")
        engine = SearchEngine()
        graph = DynamicGraph.load(engine.documents) if dynamic_request else None
        classifier = (IntentClassifier(cache_only=args.cache_only_intent)
                      if sweep or any(mode in DYNAMIC_MODES and mode not in (ORACLE_MODE, ALL_INTENTS_MODE)
                                      for mode in modes) else None)
        with (nullcontext() if sweep else connect_graph()) as driver:
            report = evaluate_formal(testset, engine, driver, graph, classifier, modes=modes, sweep=sweep,
                                     order_compare=args.order_compare)
        if report["api"] and report["api"]["billing_blocked"]:
            print("DeepSeek HTTP 402：已停止新增请求，缺失缓存的问题使用关键词兜底。", file=sys.stderr)
        print_formal(report)
        return
    engine = SearchEngine(
        rerank=any(mode in (*RERANK_MODES, *FUSION_MODES) for mode in modes),
        rerank_precision=args.precision,
    )
    expand_modes = (*EXPAND_MODES, FUSION_MODES[1], GRAPH_RRF_MODE, KG_RRF_MODE)
    connection = connect_graph() if any(mode in expand_modes for mode in modes) else nullcontext()
    with connection as driver:
        details, summary = evaluate(
            testset, modes, args.k, engine, driver, args.rrf_k, args.decay, args.pool, args.seeds
        )
    for row in details:
        print(json.dumps(row, ensure_ascii=False))

    if args.mode in ("d1", "d2"):
        print(f"重排权重精度 {args.precision}（{WEIGHTS_BY_PRECISION[args.precision]}）")
    print()
    print("| 指标 | " + " | ".join(modes) + " |")
    print("| --- | " + " | ".join("---" for _ in modes) + " |")
    metrics = (
        (f"宏平均 Recall@{args.k}", "recall", ".4f"),
        ("宏平均候选池召回", "pool_recall", ".4f"),
        ("计入平均的题数", "questions", "d"),
        ("平均查询耗时（秒/题）", "seconds", ".4f"),
    )
    for group, _ in GROUPS:
        for label, metric, precision in metrics:
            values = [summary[group][mode][metric] for mode in modes]
            print(f"| {group} · {label} | " + " | ".join(
                format(value, precision) if value is not None else "N/A" for value in values
            ) + " |")


if __name__ == "__main__":
    main()
