from unittest.mock import MagicMock

from tokenizers import Tokenizer
from tokenizers.models import WordLevel
from tokenizers.pre_tokenizers import Whitespace
from tokenizers.processors import TemplateProcessing

from scripts.eval_recall import evaluate
from src.retrieval.corpus import index_text
from src.retrieval.reranker import MAX_LENGTH, configure_tokenizer
from src.retrieval.search import RERANK_MODES, SearchEngine, merge_candidate_pool


def test_merge_candidate_pool_deduplicates_and_keeps_all_edges():
    baseline = [{"id": "a", "score": 0.03, "sources": ["bm25"]}]
    edge = {"type": "CITES", "src": "b", "dst": "a"}
    other_edge = {"type": "CITES", "src": "c", "dst": "b"}
    merged = merge_candidate_pool(baseline, [
        {"id": "b", "seed_id": "a", "edge": edge},
        {"id": "b", "seed_id": "c", "edge": other_edge},
        {"id": "a", "seed_id": "b", "edge": edge},
        {"id": "repealed", "seed_id": "a", "edge": {}},
    ], {"a", "b", "c"})

    assert [candidate["id"] for candidate in merged] == ["a", "b"]
    assert merged[0]["sources"] == ["bm25", "expand"]
    assert merged[1]["expansions"] == [
        {"seed_id": "a", "edge": edge}, {"seed_id": "c", "edge": other_edge},
    ]
    assert baseline == [{"id": "a", "score": 0.03, "sources": ["bm25"]}]


def test_reranker_truncates_pair_including_special_tokens_without_padding():
    tokenizer = Tokenizer(WordLevel({
        "[UNK]": 0, "[CLS]": 1, "[SEP]": 2, "query": 3, "cite": 4, "text": 5,
    }, unk_token="[UNK]"))
    tokenizer.pre_tokenizer = Whitespace()
    tokenizer.post_processor = TemplateProcessing(
        single="[CLS] $A [SEP]",
        pair="[CLS] $A [SEP] $B:1 [SEP]:1",
        special_tokens=[("[CLS]", 1), ("[SEP]", 2)],
    )
    tokenizer.enable_padding(length=1024)
    short, long = configure_tokenizer(tokenizer).encode_batch([
        ("query", "cite text"), ("query", "cite " + "text " * MAX_LENGTH),
    ])

    assert short.ids == [1, 3, 2, 4, 5, 2]
    assert len(long.ids) == MAX_LENGTH
    assert long.ids[:5] == short.ids[:5]
    assert long.ids[-1] == 2


def test_rerank_modes_measure_pool_and_top_k_separately(monkeypatch):
    engine = SearchEngine.__new__(SearchEngine)
    article = {
        "cite": "《示例法》第一条",
        "status": "partially_repealed",
        "paragraphs": [
            {"status": "valid", "text": "有效款", "items": []},
            {"status": "repealed", "text": "失效款", "items": []},
        ],
    }
    engine.documents = {"a": index_text(article), "b": "引文\n条文", "c": "近邻"}
    engine.hybrid = MagicMock(return_value=[{"id": key, "sources": ["vector"]} for key in "abc"])
    engine.reranker = MagicMock()
    engine.reranker.score.side_effect = [[2.0, 1.0], [2.0, 1.0, 3.0]]
    neighbors = MagicMock(return_value=[{
        "id": "c", "seed_id": "a", "edge": {"type": "CITES", "src": "a", "dst": "c"},
    }])
    monkeypatch.setattr("src.retrieval.search.citation_neighbors", neighbors)
    driver = object()
    gold = ["a", "a", "b", "c"]
    details, summary = evaluate(
        [{"qid": "test", "question": "问题", "gold_articles": gold, "has_ref_edge": True}],
        RERANK_MODES, 1, engine, driver, pool=2, seeds=1,
    )

    neighbors.assert_called_once_with(driver, ["a"])
    engine.reranker.score.assert_called_with("问题", ["《示例法》第一条\n有效款", "引文\n条文", "近邻"])
    base, expanded = (details[0][mode] for mode in RERANK_MODES)
    assert base["hits"] == ["a"]
    assert base["candidate_pool"] == {"recall": 2 / 3, "hits": ["a", "b"]}
    assert expanded["candidate_pool"] == {"recall": 1, "hits": ["a", "b", "c"]}
    assert expanded["recall"] == base["recall"] == 1 / 3
    assert expanded["recovered"] == ["c"]
    assert expanded["lost"] == ["a"]
    assert summary["有引用边"]["hybrid_expand_rerank"]["pool_recall"] == 1
    assert summary["无引用边"]["hybrid_expand_rerank"]["pool_recall"] is None
