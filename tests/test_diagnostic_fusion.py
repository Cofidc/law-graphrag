import pytest

from src.retrieval.search import fuse_rerank, graph_rrf, rrf


def test_rerank_fusion_uses_full_hybrid_rank_and_keeps_provenance():
    full_ranking = [{"id": article_id} for article_id in ["z", "b", "c", "d", "a"]]
    provenance = [{"seed_id": "z", "edge": {"src": "z", "dst": "a"}}]
    reranking = [
        {"id": "a", "score": 9.0, "expansions": provenance},
        {"id": "z", "score": 2.0},
    ]

    fused = fuse_rerank(full_ranking, reranking)

    assert [row["id"] for row in fused] == ["z", "a"]
    assert fused[0]["score"] == pytest.approx(1 / 61 + 1 / 62)
    assert fused[1]["score"] == pytest.approx(1 / 65 + 1 / 61)
    assert fused[1]["expansions"] == provenance
    assert reranking[0]["score"] == 9.0


def test_graph_rrf_uses_seed_then_hybrid_rank_and_one_vote_per_neighbor():
    bm25 = ["a", "b"]
    vectors = ["b", "c", "d", "e", "a"]
    hybrid = rrf(bm25, vectors)
    seeds = [row["id"] for row in hybrid[:2]]
    neighbors = [
        {"id": neighbor, "seed_id": seed, "edge": {"src": seed, "dst": neighbor}}
        for seed, neighbor in [("a", "c"), ("a", "d"), ("b", "e"), ("b", "d"), ("b", "excluded")]
    ]

    result = {row["id"]: row for row in graph_rrf(bm25, vectors, hybrid, neighbors, seeds)}

    assert set(result) == set(vectors)
    assert result["d"]["score"] == pytest.approx(1 / 63 + 1 / 61)
    assert result["e"]["score"] == pytest.approx(1 / 64 + 1 / 62)
    assert result["c"]["score"] == pytest.approx(1 / 62 + 1 / 63)
    assert result["d"]["sources"] == ["vector", "expand"]
    assert [edge["seed_id"] for edge in result["d"]["expansions"]] == ["b", "a"]


def test_graph_rrf_without_neighbors_matches_hybrid():
    bm25, vectors = ["a"], ["b", "a"]
    hybrid = rrf(bm25, vectors)
    assert graph_rrf(bm25, vectors, hybrid, [], []) == hybrid
