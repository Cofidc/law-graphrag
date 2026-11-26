from pathlib import Path
from unittest.mock import MagicMock

import numpy as np
import pytest

from scripts.eval_recall import evaluate, recall_at_k
from scripts.import_neo4j import import_graph
from src.retrieval.corpus import index_text, read_jsonl
from src.retrieval.embeddings import DIMENSION, article_embeddings
from src.retrieval.graph import DATA
from src.retrieval.search import SearchEngine, merge_expansion, rrf, tokenize


def test_import_graph():
    articles = read_jsonl(DATA / "articles.jsonl")
    edges = read_jsonl(DATA / "edges_refs.jsonl")
    counts = {"Law": 8, "Article": 537, "CONTAINS": 537, "CITES": 97}
    driver = MagicMock()
    session = driver.session.return_value.__enter__.return_value
    session.run.return_value.single.return_value.data.return_value = counts
    tx = MagicMock()
    session.execute_write.side_effect = lambda write: write(tx)

    assert import_graph(driver, articles, edges) == counts
    assert any("REQUIRE a.id IS UNIQUE" in call.args[0] for call in session.run.call_args_list)
    node_write, cite_write = tx.run.call_args_list
    assert "MERGE (article:Article" in node_write.args[0]
    assert "MERGE (src)-[ref:CITES]->(dst)" in cite_write.args[0]
    assert len(node_write.kwargs["rows"]) == 537
    assert cite_write.kwargs["edges"] == [
        {
            "src": edge["src"],
            "dst": edge["dst"],
            "properties": {
                field: edge[field] for field in ("evidence", "src_paragraph", "dst_paragraph", "dst_item")
            },
        }
        for edge in edges if edge["resolved"]
    ]
    assert len(cite_write.kwargs["edges"]) == 97


def test_tokenize():
    assert tokenize("试用期，劳动合同、ABC！") == ["试用期", "劳动合同", "abc"]


def test_index_text_filters_repealed_paragraphs():
    article = next(a for a in read_jsonl(DATA / "articles.jsonl") if a["id"] == "jieshi1:32")
    assert article["paragraphs"][0]["text"] not in index_text(article)
    assert article["paragraphs"][1]["text"] in index_text(article)
    assert index_text({**article, "status": "repealed"}) is None


def test_rrf():
    results = rrf(["a", "b"], ["c", "a"], k=60)
    assert [row["id"] for row in results] == ["a", "c", "b"]
    assert results[0]["score"] == pytest.approx(1 / 61 + 1 / 62)
    assert results[0]["sources"] == ["bm25", "vector"]
    assert rrf(["a"], [], k=1)[0]["score"] == 0.5


def test_embedding_cache_reuses_vectors_and_tracks_changed_text(tmp_path):
    encoder = MagicMock()
    encoder.encode.return_value = np.ones((1, DIMENSION), dtype=np.float32)
    vectors = article_embeddings(encoder, {"a": "旧文本"}, tmp_path)
    cached = article_embeddings(encoder, {"a": "旧文本"}, tmp_path)
    np.testing.assert_array_equal(cached, vectors)
    encoder.encode.assert_called_once_with(["旧文本"])

    article_embeddings(encoder, {"a": "新文本"}, tmp_path)
    assert encoder.encode.call_count == 2


def test_merge_expansion():
    baseline = [
        {"id": "a", "score": 0.030, "sources": ["bm25", "vector"]},
        {"id": "b", "score": 0.020, "sources": ["vector"]},
        {"id": "d", "score": 0.012, "sources": ["vector"]},
        {"id": "c", "score": 0.005, "sources": ["vector"]},
    ]
    inbound = {"type": "CITES", "src": "c", "dst": "a", "evidence": "第三条"}
    neighbors = [
        {"id": "c", "seed_id": "b", "edge": {"type": "CITES", "src": "b", "dst": "c"}},
        {"id": "c", "seed_id": "a", "edge": inbound},
        {"id": "b", "seed_id": "a", "edge": {"type": "CITES", "src": "a", "dst": "b"}},
        {"id": "repealed", "seed_id": "a", "edge": {}},
    ]
    merged = merge_expansion(baseline, neighbors, {"a", "b", "c", "d"})
    assert len(merged) == len(baseline)
    assert [row["id"] for row in merged[:3]] == ["a", "b", "c"]
    assert merged[2] == {
        "id": "c",
        "score": 0.015,
        "sources": ["expand"],
        "expansion": {"seed_id": "a", "edge": inbound},
    }
    assert baseline[-1]["score"] == 0.005


def test_recall_at_k_deduplicates_hits_and_handles_empty_gold():
    assert recall_at_k([{"id": "a"}, {"id": "a"}, {"id": "b"}], ["a", "b"], 2) == {
        "recall": 0.5,
        "hits": ["a"],
    }
    assert recall_at_k([], [], 10) == {"recall": None, "hits": []}


def test_evaluate_reports_recovered_and_lost_on_fixture():
    fixture = Path(__file__).parent / "fixtures" / "stage1_recall.jsonl"
    questions = read_jsonl(fixture)
    engine = SearchEngine.__new__(SearchEngine)
    engine.hybrid = MagicMock()
    engine.expand = MagicMock()
    engine.hybrid.side_effect = [[{"id": row["gold_articles"][0]}] for row in questions]
    engine.expand.side_effect = [[{"id": row["gold_articles"][1]}] for row in questions]
    details, summary = evaluate(questions, ("hybrid", "hybrid_expand"), 1, engine)

    assert engine.hybrid.call_count == 3
    assert details[0]["recovered"] == ["ldhtf:39"]
    assert details[0]["lost"] == ["ldhtf:21"]
    for mode in ("hybrid", "hybrid_expand"):
        assert summary["全部"][mode]["questions"] == 3
        assert summary["全部"][mode]["recall"] == 1 / 3
