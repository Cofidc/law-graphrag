import argparse
import json
import sys
from contextlib import nullcontext
from pathlib import Path
from time import perf_counter

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.retrieval.dynamic import ALL_INTENTS_MODE, DYNAMIC_MODES, ORACLE_MODE, DynamicGraph
from src.retrieval.graph import connect_graph
from src.retrieval.intent import INTENTS, IntentClassifier
from src.retrieval.kg import KG_RRF_MODE
from src.retrieval.search import (
    EXPAND_MODES, GRAPH_RRF_MODE, MODES, RERANK_MODES, SearchEngine, add_search_options, rrf,
    validate_search_options,
)


def main():
    parser = argparse.ArgumentParser(description="法条混合检索")
    parser.add_argument("question")
    dynamic_modes = tuple(mode for mode in DYNAMIC_MODES if mode != ORACLE_MODE)
    parser.add_argument("--mode", choices=(*MODES, GRAPH_RRF_MODE, KG_RRF_MODE, *dynamic_modes, "all"), default="hybrid")
    parser.add_argument("--cache-only-intent", action="store_true")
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
    dynamic = DynamicGraph.load(engine.documents) if args.mode in dynamic_modes else None
    with connection as driver:
        for mode in modes:
            started = perf_counter()
            if mode in dynamic_modes:
                ranks = engine.retrieval_ranks(args.question)
                results = rrf(*ranks, args.rrf_k)
                if mode == ALL_INTENTS_MODE:
                    intents, outside, source = INTENTS, None, "all"
                else:
                    classifier = IntentClassifier(cache_only=args.cache_only_intent)
                    prediction = classifier.classify(args.question)
                    intents, outside, source = prediction.intents, prediction.out_of_scope, prediction.source
                    if classifier.api.billing_blocked:
                        print("DeepSeek HTTP 402：本题使用关键词兜底。", file=sys.stderr)
                ranked = engine.dynamic_rrf(ranks, results, dynamic, intents, mode,
                                            k=args.k, rrf_k=args.rrf_k, seeds=args.seeds)
                output[mode] = {"intent": {"intents": sorted(intents), "out_of_scope": outside, "source": source},
                                "results": engine.top_k(ranked, args.k)}
                durations[mode] = perf_counter() - started
                continue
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
