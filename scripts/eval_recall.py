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
from src.retrieval.graph import connect_graph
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
               "kg_compare": ("hybrid", GRAPH_RRF_MODE, KG_RRF_MODE)}


def recall_at_k(results, gold_articles, k):
    gold = set(gold_articles)
    hits = sorted(gold.intersection(result["id"] for result in results[:k]))
    return {"recall": len(hits) / len(gold) if gold else None, "hits": hits}


def average(values):
    return mean(values) if values else None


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
    parser.add_argument("--testset", type=Path, required=True)
    parser.add_argument("--mode", choices=(*MODES, GRAPH_RRF_MODE, KG_RRF_MODE, "all", *DIAGNOSTICS), default="all")
    parser.add_argument(
        "--precision", choices=WEIGHTS_BY_PRECISION, default="int8", help="D1、D2 的重排权重精度"
    )
    add_search_options(parser)
    args = parser.parse_args()
    validate_search_options(parser, args)
    if args.precision != "int8" and args.mode not in ("d1", "d2"):
        parser.error("--precision fp16 仅用于 D1、D2。")

    testset = read_jsonl(args.testset)
    if not testset:
        parser.error("测试集不能为空。")
    for row in testset:
        if (
            not isinstance(row.get("qid"), str)
            or not isinstance(row.get("question"), str)
            or not row["question"].strip()
            or not isinstance(row.get("gold_articles"), list)
            or not all(isinstance(article_id, str) for article_id in row["gold_articles"])
            or ("has_ref_edge" in row and not isinstance(row["has_ref_edge"], bool))
        ):
            parser.error(f"测试集记录格式无效，qid={row.get('qid')!r}。")

    modes = MODES if args.mode == "all" else DIAGNOSTICS.get(args.mode, (args.mode,))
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
