import argparse
import json
import sys
from contextlib import nullcontext
from pathlib import Path
from time import perf_counter

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.retrieval.graph import connect_graph
from src.retrieval.kg import KG_RRF_MODE
from src.retrieval.search import (
    EXPAND_MODES, GRAPH_RRF_MODE, MODES, RERANK_MODES, SearchEngine, add_search_options, rrf,
    validate_search_options,
)


def main():
    parser = argparse.ArgumentParser(description="法条混合检索")
    parser.add_argument("question")
    parser.add_argument("--mode", choices=(*MODES, GRAPH_RRF_MODE, KG_RRF_MODE, "all"), default="hybrid")
    add_search_options(parser)
    args = parser.parse_args()
    validate_search_options(parser, args)
    if not args.question.strip():
        parser.error("问题不能为空。")

    modes = MODES if args.mode == "all" else (args.mode,)
    engine = SearchEngine(rerank=any(mode in RERANK_MODES for mode in modes))
    graph_modes = (GRAPH_RRF_MODE, KG_RRF_MODE)
    connection = connect_graph() if any(mode in (*EXPAND_MODES, *graph_modes) for mode in modes) else nullcontext()
    output = {}
    durations = {}
    with connection as driver:
        for mode in modes:
            started = perf_counter()
            if mode in graph_modes:
                ranks = engine.retrieval_ranks(args.question)
                results = rrf(*ranks, args.rrf_k)
                ranked = (engine.kg_rrf(ranks, results, driver, args.rrf_k) if mode == KG_RRF_MODE
                          else engine.graph_rrf(ranks, results, driver, args.rrf_k, args.seeds))
            else:
                results = engine.hybrid(args.question, args.rrf_k)
                ranked, _ = engine.rank_candidates(
                    args.question, results, mode, driver, args.decay, args.pool, args.seeds
                )
            output[mode] = engine.top_k(ranked, args.k)
            durations[mode] = perf_counter() - started
    print(json.dumps(output if args.mode == "all" else output[args.mode], ensure_ascii=False, indent=2))
    for mode, elapsed in durations.items():
        label = f"{mode} " if args.mode == "all" else ""
        print(f"{label}模型加载和索引就绪后，查询耗时 {elapsed:.3f} 秒", file=sys.stderr)


if __name__ == "__main__":
    main()
