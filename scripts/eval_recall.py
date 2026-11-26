import argparse
import json
import sys
from contextlib import nullcontext
from pathlib import Path
from statistics import mean

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.retrieval.corpus import read_jsonl
from src.retrieval.graph import connect_graph
from src.retrieval.search import MODES, SearchEngine, add_search_options, validate_search_options


def recall_at_k(results, gold_articles, k):
    gold = set(gold_articles)
    hits = sorted(gold.intersection(result["id"] for result in results[:k]))
    return {"recall": len(hits) / len(gold) if gold else None, "hits": hits}


def evaluate(testset, modes, k, engine, driver=None, rrf_k=60, decay=0.5):
    details = []
    for question in testset:
        gold = question["gold_articles"]
        results = engine.hybrid(question["question"], rrf_k)
        baseline = recall_at_k(results, gold, k)
        row = {field: question[field] for field in ("qid", "question", "gold_articles")}
        if "hybrid" in modes:
            row["hybrid"] = baseline
        if "hybrid_expand" in modes:
            expanded = recall_at_k(engine.expand(results, driver, decay), gold, k)
            row["hybrid_expand"] = expanded
            row["recovered"] = sorted(set(expanded["hits"]) - set(baseline["hits"]))
            row["lost"] = sorted(set(baseline["hits"]) - set(expanded["hits"]))
        details.append(row)

    summary = {}
    for mode in modes:
        values = [row[mode]["recall"] for row in details if row[mode]["recall"] is not None]
        summary[mode] = {"questions": len(values), "recall": mean(values) if values else None}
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
        ):
            parser.error(f"测试集记录格式无效，qid={row.get('qid')!r}。")

    modes = MODES if args.mode == "all" else (args.mode,)
    engine = SearchEngine()
    connection = connect_graph() if "hybrid_expand" in modes else nullcontext()
    with connection as driver:
        details, summary = evaluate(testset, modes, args.k, engine, driver, args.rrf_k, args.decay)
    for row in details:
        print(json.dumps(row, ensure_ascii=False))

    averages = [summary[mode]["recall"] for mode in modes]
    print()
    print("| 指标 | " + " | ".join(modes) + " |")
    print("| --- | " + " | ".join("---" for _ in modes) + " |")
    print(f"| 宏平均 Recall@{args.k} | " + " | ".join(
        f"{value:.4f}" if value is not None else "N/A" for value in averages
    ) + " |")
    print("| 计入平均的题数 | " + " | ".join(str(summary[mode]["questions"]) for mode in modes) + " |")


if __name__ == "__main__":
    main()
