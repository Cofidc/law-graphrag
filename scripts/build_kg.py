import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dotenv import load_dotenv

from src.kg.align import THRESHOLD, align_terms
from src.kg.api import MODEL, CachedCalls, DeepSeek, RequestFailed, call_summary, now, write_json
from src.kg.elaborates import MIN_CONFIDENCE, TOP_K, candidate_pairs, elaboration_edges, judge_pairs
from src.kg.extraction import extract_articles
from src.kg.output import EDGE_TYPES, NODE_LABELS, add_extracted, hub_candidates, identify_edges, write_jsonl, write_review
from src.kg.rules import rule_graph
from src.kg.sample import PILOT_SEED, select_pilot
from src.retrieval.corpus import read_jsonl
from src.retrieval.embeddings import BgeM3

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


class LazyEncoder:
    def __init__(self):
        self.encoder = None

    def encode(self, texts):
        if self.encoder is None:
            self.encoder = BgeM3()
        return self.encoder.encode(texts)


def model_registry(api, kg_dir):
    path = kg_dir / "raw" / "models.json"
    if path.exists():
        registry = json.loads(path.read_text(encoding="utf-8"))
        if api.model in registry["available"]:
            return registry, 0
    models = api.client.list_models()
    if api.model not in models:
        raise RequestFailed(f"模型 {api.model} 不在可用清单中：{', '.join(models)}")
    registry = {"available": models, "checked_at": now()}
    write_json(path, registry)
    return registry, 1


def build(data, selected, articles, references, api, encoder, pilot):
    kg_dir = data / "kg"
    if pilot:
        write_json(kg_dir / "pilot_ids.json", [article["id"] for article in selected])
    registry, discovery_requests = model_registry(api, kg_dir)
    articles_by_id = {article["id"]: article for article in articles}
    nodes, edges = rule_graph(articles_by_id)

    print(f"抽取 {len(selected)} 条法条…", flush=True)
    terms, discarded, extract_calls = extract_articles(selected, api)
    pairs = list(candidate_pairs(articles, selected, references, encoder, data / "cache"))
    print(f"判定 {len(pairs)} 个 ELABORATES 候选对…", flush=True)
    verdicts, elaborates_calls = judge_pairs(pairs, api)
    edges.extend(elaboration_edges(verdicts))

    print(f"对齐 {len(terms)} 条已通过校验的抽取项…", flush=True)
    terms, synonyms, merges, alignment_decisions, align_calls = align_terms(terms, encoder, api)
    nodes, conflicts = add_extracted(nodes, edges, terms, merges)
    edges = identify_edges(edges)
    node_counts = Counter(node["label"] for node in nodes.values())
    edge_counts = Counter(edge["type"] for edge in edges)
    calls = extract_calls + elaborates_calls + align_calls
    failures = [
        {"stage": stage, "key": key, "failure": row.get("failure"),
         "request_errors": row.get("errors") or row.get("generation_errors", [])}
        for stage, key, row in calls if row.get("errors") or row.get("generation_errors") or row.get("failure")
    ]
    incomplete = any(row.get("failure") for _, _, row in calls) or any(
        row["outcome"] == "invalid_verdict" for row in verdicts
    )
    api_summary = call_summary(row for _, _, row in calls)
    api_summary["model_discovery_requests"] = discovery_requests
    api_summary["by_stage"] = {
        stage: call_summary(row for kind, _, row in calls if kind == stage)
        for stage in ("extract", "elaborates", "align")
    }
    log = {
        "schema": "0.1", "mode": "pilot" if pilot else "full", "status": "incomplete" if incomplete else "complete",
        "built_at": now(), "model": api.model, "temperature": 0, "thinking": "disabled",
        "model_registry": registry, "pilot_seed": PILOT_SEED if pilot else None,
        "source_article_count": len(selected), "candidate_corpus_article_count": len(articles),
        "nodes": {label: node_counts[label] for label in NODE_LABELS},
        "edges": {kind: edge_counts[kind] for kind in EDGE_TYPES},
        "discarded_counts": dict(Counter(row["reason"] for row in discarded)),
        "discarded": discarded,
        "align": {"threshold": THRESHOLD, "merges": merges, "decisions": alignment_decisions,
                  "attribute_conflicts": conflicts},
        "elaborates": {"top_k": TOP_K, "min_confidence": MIN_CONFIDENCE,
                       "outcomes": dict(Counter(row["outcome"] for row in verdicts)), "decisions": verdicts},
        "api": api_summary, "api_failures_and_retries": failures,
        "hub_candidates": hub_candidates(nodes, edges),
    }
    write_json(kg_dir / "build_log.json", log)
    if pilot:
        write_review(kg_dir / "pilot_review.md", selected, nodes, edges, verdicts, discarded, failures, articles_by_id)
    if incomplete:
        raise RequestFailed("存在未完成的请求或判定，详情见 build_log.json。")
    write_json(kg_dir / "synonyms.json", synonyms)
    write_jsonl(kg_dir / "nodes.jsonl", sorted(nodes.values(), key=lambda node: node["id"]))
    write_jsonl(kg_dir / "edges.jsonl", edges)
    print(json.dumps({key: log[key] for key in ("nodes", "edges", "discarded_counts")}, ensure_ascii=False))
    print(f"合并 {len(merges)} 项，API 本轮尝试 {api_summary['attempts']} 次，"
          f"缓存命中 {api_summary['cache_hits']} 次，整批响应估算不超过 USD {api_summary['estimated_peak_usd']:.4f}。")


def main():
    parser = argparse.ArgumentParser(description="构建劳动争议法律知识图谱")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--pilot", action="store_true", help="按法规分层抽取 40 条")
    mode.add_argument("--full", action="store_true", help="抽取全部有效法条")
    args = parser.parse_args()
    load_dotenv(ROOT / ".env")
    articles = read_jsonl(DATA / "articles.jsonl")
    selected = select_pilot(articles) if args.pilot else [a for a in articles if a["status"] != "repealed"]
    references = read_jsonl(DATA / "edges_refs.jsonl")
    api = CachedCalls(DeepSeek(os.getenv("DEEPSEEK_API_KEY")), DATA / "kg" / "raw")
    try:
        build(DATA, selected, articles, references, api, LazyEncoder(), args.pilot)
    except RequestFailed as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()

