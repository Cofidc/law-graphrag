import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dotenv import load_dotenv

from src.kg.align import QUERY_ALIASES, THRESHOLD, align_terms
from src.kg.api import MODEL, CachedCalls, DeepSeek, RequestFailed, call_summary, now, write_json
from src.kg.article_pairs import CROSS_TOP_K, LIABILITY_TOP_K, MIN_CONFIDENCE, candidate_pairs, judge_pairs
from src.kg.connectivity import check_questions
from src.kg.extraction import ExistingNames, extract_articles, valid_text
from src.kg.output import EDGE_TYPES, NODE_LABELS, add_extracted, degree_stats, identify_edges, write_jsonl, write_review
from src.kg.rules import rule_graph
from src.kg.sample import PILOT_SEED, ordered_articles, pilot_scope, select_pilot
from src.kg.sanctions import candidate_stats, discover_sanctions
from src.kg.synonym_rules import add_synonym_edges
from src.retrieval.corpus import index_text, read_jsonl
from src.retrieval.embeddings import BgeM3, article_embeddings

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SCHEMA = "0.3"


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
    if not api.allow_network:
        raise RequestFailed("仅缓存模式缺少已验证的模型清单。")
    models = api.client.list_models()
    if api.model not in models:
        raise RequestFailed(f"模型 {api.model} 不在可用清单中：{', '.join(models)}")
    registry = {"available": models, "checked_at": now()}
    write_json(path, registry)
    return registry, 1


def build(data, selected, articles, references, manifest, api, encoder, scope, questions, *, pilot):
    kg_dir = data / "kg"
    if pilot:
        write_json(kg_dir / "pilot_scope.json", scope)
    registry, discovery_requests = model_registry(api, kg_dir)
    articles_by_id = {article["id"]: article for article in articles}
    nodes, edges = rule_graph(articles_by_id)
    documents = {article["id"]: text for article in articles if (text := index_text(article)) is not None}
    vectors = dict(zip(documents, article_embeddings(encoder, documents, data / "cache")))
    original_text = "\n\n".join(valid_text(article) for article in articles if article["id"] in vectors)
    normalizations = []

    print(f"抽取 {len(selected)} 条法条…", flush=True)
    names = ExistingNames(vectors, encoder, original_text)
    replay_names = ExistingNames(vectors, encoder, original_text) if not pilot else None
    replay_ids = set(scope["selected_ids"]) if not pilot else set()
    terms, discarded, extract_calls = extract_articles(
        selected, api, names, normalizations, replay_names=replay_names, replay_ids=replay_ids, progress=True
    )
    print("发现法律责任章条文的罚则候选…", flush=True)
    proposals, sanction_drops, sanction_calls = discover_sanctions(ordered_articles(articles, manifest), selected, api)
    pairs = candidate_pairs(articles, selected, references, vectors, proposals)
    print(f"判定 {len(pairs)} 个法条候选对…", flush=True)
    verdicts, pair_calls = judge_pairs(pairs, api, {law["slug"]: law for law in manifest})
    edges.extend(row["edge"] for row in verdicts if row["edge"])

    print(f"对齐 {len(terms)} 条已通过校验的抽取项…", flush=True)
    terms, synonyms, merges, alignment_decisions, align_calls = align_terms(terms, encoder, api, original_text)
    nodes, conflicts = add_extracted(nodes, edges, terms)
    rule_about_count = add_synonym_edges(selected, synonyms, nodes, edges)
    edges = identify_edges(edges)
    node_counts = Counter(node["label"] for node in nodes.values())
    edge_counts = Counter(edge["type"] for edge in edges)
    calls = extract_calls + sanction_calls + pair_calls + align_calls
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
        for stage in ("extract", "sanctions_candidates", "article_pairs", "align")
    }
    connectivity = check_questions(questions, references, edges)
    degrees = degree_stats(nodes, edges)
    normalized_counts = Counter(row["field"] for row in normalizations)
    log = {
        "schema": SCHEMA, "mode": "pilot" if pilot else "full", "status": "incomplete" if incomplete else "complete",
        "built_at": now(), "model": api.model, "temperature": 0, "thinking": "disabled",
        "model_registry": registry, "pilot_seed": PILOT_SEED if pilot else None,
        "source_article_count": len(selected), "candidate_corpus_article_count": len(articles),
        "pilot_prompt_reuse": {
            "article_count": len(replay_ids),
            "cached": sum(row.get("hit", False) for _, key, row in extract_calls if key in replay_ids),
        },
        "nodes": {label: node_counts[label] for label in NODE_LABELS},
        "edges": {kind: edge_counts[kind] for kind in EDGE_TYPES},
        "discarded_counts": dict(Counter(row["reason"] for row in discarded)),
        "discarded": discarded,
        "normalized_counts": {field: normalized_counts[field] for field in ("paragraph", "item")},
        "normalizations": normalizations,
        "align": {"threshold": THRESHOLD, "merges": merges, "decisions": alignment_decisions,
                  "attribute_conflicts": conflicts},
        "article_pairs": {"cross_top_k": CROSS_TOP_K, "liability_top_k": LIABILITY_TOP_K,
                          "min_confidence": MIN_CONFIDENCE,
                          "outcomes": dict(Counter(row["outcome"] for row in verdicts)), "decisions": verdicts},
        "sanctions": {**candidate_stats(verdicts), "model_proposals_before_cites_filter": len(proposals),
                      "discarded_proposals": sanction_drops},
        "rule_about_edges": rule_about_count,
        "api": api_summary, "api_failures_and_retries": failures,
        "degrees": degrees, "connectivity": connectivity,
    }
    report_suffix = "_partial" if incomplete else ""
    review_name = f"{'pilot' if pilot else 'full'}{report_suffix}_review.md"
    log_name = f"{'pilot' if pilot else 'full'}_partial_build_log.json" if incomplete else "build_log.json"
    write_json(kg_dir / log_name, log)
    if pilot:
        write_review(kg_dir / review_name, selected, nodes, edges, verdicts, discarded,
                     normalizations, failures, scope, connectivity)
    else:
        review_ids = set(scope["original_pilot_ids"])
        review_articles = [row for row in selected if row["id"] in review_ids]
        write_review(kg_dir / review_name, review_articles, nodes, edges, verdicts, discarded,
                     normalizations, failures, scope, connectivity, articles_by_id)
    if incomplete:
        raise RequestFailed(f"存在未完成的请求或判定，详情见 {log_name}。")
    write_json(kg_dir / "synonyms.json", synonyms)
    write_json(kg_dir / "query_aliases.json", QUERY_ALIASES)
    write_jsonl(kg_dir / "nodes.jsonl", sorted(nodes.values(), key=lambda node: node["id"]))
    write_jsonl(kg_dir / "edges.jsonl", edges)
    print(json.dumps({key: log[key] for key in ("nodes", "edges", "discarded_counts", "normalized_counts")}, ensure_ascii=False))
    print(f"桥接有效率 {degrees['bridge_nodes']}/{degrees['middle_nodes']}（{degrees['bridge_rate']:.2%}）。")
    print(f"合并 {len(merges)} 项，API 本轮尝试 {api_summary['attempts']} 次，"
          f"缓存命中 {api_summary['cache_hits']} 次，整批响应估算不超过 USD {api_summary['estimated_peak_usd']:.4f}。")


def main():
    parser = argparse.ArgumentParser(description="构建劳动争议法律知识图谱")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pilot", action="store_true", help="原分层抽样加 20 题标准法条")
    mode.add_argument("--full", action="store_true", help="抽取全部有效法条")
    parser.add_argument("--cache-only", action="store_true", help="仅使用已有响应缓存，缺失时输出部分核对报告")
    args = parser.parse_args()
    load_dotenv(ROOT / ".env")
    articles = read_jsonl(DATA / "articles.jsonl")
    manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    pilot_file = DATA / "kg" / "pilot_ids.json"
    if not pilot_file.exists():
        write_json(pilot_file, [article["id"] for article in select_pilot(articles)])
    ids = json.loads(pilot_file.read_text(encoding="utf-8"))
    questions = read_jsonl(DATA / "testset" / "cross_draft.jsonl")
    pilot_selected, scope = pilot_scope(articles, manifest, ids, questions)
    selected = pilot_selected if args.pilot else ordered_articles([a for a in articles if a["status"] != "repealed"], manifest)
    references = read_jsonl(DATA / "edges_refs.jsonl")
    api = CachedCalls(DeepSeek(os.getenv("DEEPSEEK_API_KEY")), DATA / "kg" / "raw" / f"v{SCHEMA}",
                      allow_network=not args.cache_only)
    try:
        build(DATA, selected, articles, references, manifest, api, LazyEncoder(), scope, questions, pilot=args.pilot)
    except RequestFailed as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()

