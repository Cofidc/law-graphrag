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
from src.retrieval.search import (
    EXPAND_MODES, MODES, RERANK_MODES, SearchEngine, add_search_options, validate_search_options,
)

GROUPS = (
    ("全部", lambda row: True),
    ("有引用边", lambda row: row["has_ref_edge"] is True),
    ("无引用边", lambda row: row["has_ref_edge"] is False),
)


def recall_at_k(results, gold_articles, k):
    gold = set(gold_articles)
    hits = sorted(gold.intersection(result["id"] for result in results[:k]))
    return {"recall": len(hits) / len(gold) if gold else None, "hits": hits}


def average(values):
    return mean(values) if values else None


def evaluate(testset, modes, k, engine, driver=None, rrf_k=60, decay=0.5, pool=30, seeds=5):
    compare_rerank = any(mode in RERANK_MODES for mode in modes)
    baseline_mode = "hybrid_rerank" if compare_rerank else "hybrid"
    run_modes = tuple(dict.fromkeys((baseline_mode, *modes)))
    details = []
    for question in testset:
        gold = question["gold_articles"]
        query = question["question"]
        started = perf_counter()
        results = engine.hybrid(query, rrf_k)
        hybrid_seconds = perf_counter() - started
        row = {field: question[field] for field in ("qid", "question", "gold_articles")}
        row["has_ref_edge"] = question.get("has_ref_edge")
        measured = {}
        for mode in run_modes:
            started = perf_counter()
            ranking, candidates = engine.rank_candidates(query, results, mode, driver, decay, pool, seeds)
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
        if compare_rerank:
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
    parser.add_argument("--mode", choices=(*MODES, "all"), default="all")
    add_search_options(parser)
    args = parser.parse_args()
    validate_search_options(parser, args)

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

    modes = MODES if args.mode == "all" else (args.mode,)
    engine = SearchEngine(rerank=any(mode in RERANK_MODES for mode in modes))
    connection = connect_graph() if any(mode in EXPAND_MODES for mode in modes) else nullcontext()
    with connection as driver:
        details, summary = evaluate(
            testset, modes, args.k, engine, driver, args.rrf_k, args.decay, args.pool, args.seeds
        )
    for row in details:
        print(json.dumps(row, ensure_ascii=False))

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
