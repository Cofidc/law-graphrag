import argparse
import json
import sys
from pathlib import Path
from time import perf_counter

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.retrieval.graph import connect_graph
from src.retrieval.search import MODES, SearchEngine, add_search_options, validate_search_options


def main():
    parser = argparse.ArgumentParser(description="法条混合检索")
    parser.add_argument("question")
    parser.add_argument("--mode", choices=MODES, default="hybrid")
    add_search_options(parser)
    args = parser.parse_args()
    validate_search_options(parser, args)
    if not args.question.strip():
        parser.error("问题不能为空。")

    engine = SearchEngine()
    started = perf_counter()
    results = engine.hybrid(args.question, args.rrf_k)
    if args.mode == "hybrid_expand":
        with connect_graph() as driver:
            results = engine.expand(results, driver, args.decay)
    output = json.dumps(engine.top_k(results, args.k), ensure_ascii=False, indent=2)
    print(output)
    print(f"模型加载和索引就绪后，查询耗时 {perf_counter() - started:.3f} 秒", file=sys.stderr)


if __name__ == "__main__":
    main()
