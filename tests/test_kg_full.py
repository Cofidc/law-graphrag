from math import log1p

import numpy as np
import pytest

from scripts.eval_recall import evaluate
from src.kg.align import BLOCKED_MERGES, align_terms
from src.kg.api import CachedCalls, RequestFailed
from src.kg.article_pairs import candidate_pairs
from src.kg.output import stratified_pair_sample
from src.kg.sanctions import discover_sanctions, parse_candidates
from src.kg.synonym_rules import add_synonym_edges
from src.retrieval.kg import KG_RRF_MODE, rank_kg_paths
from src.retrieval.search import GRAPH_RRF_MODE


def test_sanctions_parser_checks_ids_reasons_and_duplicates():
    rows, dropped = parse_candidates({"candidates": [
        {"id": "x:2", "reason": "对应禁止事项"}, {"id": "x:2", "reason": "重复"},
        {"id": "x:1", "reason": "自身"}, {"id": "x:3", "reason": ""}, {"id": "z:1", "reason": "越界"},
    ]}, "x:1", {"x:1", "x:2", "x:3"})
    assert rows == [("x:2", "对应禁止事项")]
    assert dropped == {"duplicate_id": 1, "ineligible_id": 2, "missing_reason": 1}


def test_implementation_regulation_discovery_includes_parent_law_and_effective_text():
    def article(slug, no, chapter=None, status="valid"):
        return {"id": f"{slug}:{no}", "slug": slug, "chapter": chapter, "status": status, "cite": f"《x》第{no}条",
                "paragraphs": [{"no": 1, "text": "有效原文", "items": [], "status": "valid"},
                               {"no": 2, "text": "已废止原文", "items": [], "status": "repealed"}]}
    source = article("ldhtf_ssl", 1, "第三章 法律责任")
    corpus = [source, article("ldhtf", 2), article("ldhtf", 3, status="repealed"), article("ldf", 4)]

    class Client:
        def call(self, stage, key, content):
            assert stage == "sanctions_candidates" and key == "ldhtf_ssl:1"
            assert "[ldhtf:2]" in content and "有效原文" in content
            assert "[ldhtf:3]" not in content and "[ldf:4]" not in content and "已废止原文" not in content
            return {"value": {"candidates": [{"id": "ldhtf:2", "reason": "罚款"}]}}

    proposals, dropped, _ = discover_sanctions(corpus, [source], Client())
    assert not dropped and proposals == [("ldhtf_ssl:1", "ldhtf:2", "罚款")]


def test_sanctions_candidate_routes_are_unioned():
    rows = [{"id": key, "slug": key.split(":")[0], "chapter": "法律责任"} for key in ("x:1", "y:2")]
    pairs = candidate_pairs(rows, rows[:1], [], {row["id"]: np.ones(1) for row in rows},
                            [("x:1", "y:2", "义务")])
    assert len(pairs) == 1
    assert [route["route"] for route in pairs[0][2]] == ["cross", "liability", "liability_model"]


def test_strict_synonym_rule_only_matches_effective_text_and_keeps_existing_about():
    def make_article(key, text, status="valid"):
        return {"id": key, "status": status, "paragraphs": [
            {"no": 1, "status": "repealed", "text": "严格异写", "items": []},
            {"no": 2, "status": "valid", "text": text, "items": []},
        ]}
    articles = [make_article("a:1", "其中有严格异写。"), make_article("a:2", "规范名"),
                make_article("a:3", "只用口语说法"), make_article("a:4", "规范名", "repealed")]
    edges = [{"src": "a:2", "dst": "Concept:规范名", "type": "ABOUT"}]
    nodes = {}
    assert add_synonym_edges(articles, {"规范名": ["严格异写"]}, nodes, edges) == 1
    assert edges[-1] == {
        "src": "a:1", "dst": "Concept:规范名", "type": "ABOUT", "source_article": "a:1", "role": "main",
        "source": "rule", "paragraph": 2, "item": None, "evidence": "严格异写",
    }
    assert add_synonym_edges(articles, {"规范名": ["严格异写"]}, nodes, edges) == 0


def test_reviewed_non_synonyms_cannot_merge_transitively():
    left, right = sorted(next(pair for pair in BLOCKED_MERGES if "职工患职业病" in pair))
    terms = [{"label": "Situation", "name": name, "aliases": []} for name in (left, right, "第三种表达")]

    class Encoder:
        def encode(self, names):
            return np.ones((len(names), 1))

    class Client:
        def call(self, *args):
            return {"value": {"decision": "yes", "reason": "fake"}}

    aligned, _, _, decisions, _ = align_terms(terms, Encoder(), Client())
    assert aligned[0]["name"] != aligned[1]["name"]
    assert any(row["blocked_by_review"] for row in decisions)


def test_path_scores_deduplicate_and_use_max_seed_score_with_tie_breaks():
    def path(seed, dst, path_id, degree=None):
        return {"seed_id": seed, "id": dst, "kind": "CITES" if degree is None else "ABOUT",
                "path_id": path_id, "degree": degree}
    paths = [
        path("s1", "d", "a", 2), path("s1", "d", "a", 2), path("s1", "d", "b", 5),
        path("s1", "a", "directa"), path("s1", "b", "directb"), path("s1", "c", "directc"),
        path("s2", "b", "directb2"), path("s2", "e", "directe"),
    ]
    ranking = rank_kg_paths(paths, ["s1", "s2"], ["s1", "s2", "e", "a", "b", "c", "d"], per_seed=2)
    assert list(ranking) == ["d", "a", "e", "b"]
    assert ranking["d"][0]["path_score"] == pytest.approx(1 / log1p(2) + 1 / log1p(5))
    assert len(ranking["d"][0]["paths"]) == 2


def test_quality_sample_fixed_strata_and_seed():
    rows = [{"edge": {"type": kind}, "a": "x:1", "b": f"y:{i}"}
            for kind, count in (("ELABORATES", 90), ("SANCTIONS", 8), ("SUPERSEDES", 2))
            for i in range(count)]
    sample = stratified_pair_sample(rows)
    assert len(sample) == 30
    assert {row["edge"]["type"] for row in sample} == {"SUPERSEDES", "SANCTIONS", "ELABORATES"}
    assert sample == stratified_pair_sample(list(reversed(rows)))


def test_billing_error_stops_uncached_calls(tmp_path):
    class Client:
        attempts = 0

        def complete(self, request):
            self.attempts += 1
            raise RequestFailed("HTTP 402")

    client = Client()
    api = CachedCalls(client, tmp_path)
    first = api.call("extract", "x:1", "one")
    second = api.call("extract", "x:2", "two")
    assert first["failure"] == second["failure"] == "billing_blocked"
    assert first["attempts"] == 1 and second["attempts"] == 0
    assert client.attempts == 1
    assert CachedCalls(client, tmp_path, allow_network=False).call("extract", "x:3", "three")["failure"] == "cache_miss"
    assert client.attempts == 1


def test_recall_reports_kg_delta_against_citation_rrf():
    class Engine:
        def retrieval_ranks(self, query):
            return [], ["a", "b", "c"]

        def rank_candidates(self, query, results, *args, **kwargs):
            return results, results

        def graph_rrf(self, *args):
            return [{"id": "b"}, {"id": "a"}, {"id": "c"}]

        def kg_rrf(self, *args):
            return [{"id": "c"}, {"id": "a"}, {"id": "b"}]

    question = {"qid": "C", "question": "例", "gold_articles": ["b", "c"], "has_ref_edge": True}
    rows, summary = evaluate([question], ("hybrid", GRAPH_RRF_MODE, KG_RRF_MODE), 1, Engine())
    assert rows[0][KG_RRF_MODE]["vs_graph_rrf"] == {"recovered": ["c"], "lost": ["b"]}
    assert rows[0][KG_RRF_MODE]["recovered"] == ["c"]
    assert summary["有引用边"][KG_RRF_MODE]["recall"] == 0.5
