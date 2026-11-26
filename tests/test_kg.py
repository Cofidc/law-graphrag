import json

import numpy as np
import pytest

from src.kg.align import align_terms, normalize_seeds
from src.kg.api import CachedCalls, RequestFailed
from src.kg.extraction import extract_articles, validate_extraction


@pytest.fixture
def article():
    return {
        "id": "law:1", "cite": "《测试法》第一条", "status": "partially_repealed",
        "text": "第一条 旧经济补偿条款。\n新的经济补偿及仲裁。\n（一）劳动者申请仲裁。",
        "paragraphs": [
            {"no": 1, "text": "旧经济补偿条款。", "items": [], "status": "repealed"},
            {"no": 2, "text": "新的经济补偿及仲裁。", "items": ["（一）劳动者申请仲裁。"], "status": "valid"},
        ],
    }


def extraction(**fields):
    return {**dict.fromkeys(("concepts", "situations", "consequences", "procedures"), []), **fields}


class FakeClient:
    def __init__(self, body):
        self.body = body
        self.requests = []

    def complete(self, request):
        self.requests.append(request)
        return {"choices": [{"message": {"content": json.dumps(self.body, ensure_ascii=False)}}]}


def concept(**updates):
    return {
        "name": "经济补偿", "role": "main", "paragraph": 2, "item": None,
        "aliases": [], "evidence": "经济补偿", **updates,
    }


@pytest.mark.parametrize(("updates", "reason"), [
    ({"evidence": "应当支付经济补偿"}, "evidence_not_verbatim"),
    ({"evidence": "旧经济补偿条款。", "paragraph": 1}, "repealed_paragraph"),
    ({"evidence": "旧经济补偿条款。"}, "evidence_location_mismatch"),
    ({"item": 1}, "evidence_location_mismatch"),
    ({"item": 2}, "invalid_item"),
])
def test_evidence_must_match_valid_original_location(article, updates, reason):
    terms, discarded = validate_extraction(article, extraction(concepts=[concept(**updates)]))
    assert terms == []
    assert [row["reason"] for row in discarded] == [reason]


def test_limits_apply_to_each_bucket(article):
    concepts = [concept(name=f"概念{n}") for n in range(4)]
    base = {"paragraph": 2, "item": None, "aliases": [], "evidence": "经济补偿"}
    situations = [{**base, "name": f"劳动者触发情形{n}", "actors": ["劳动者"]} for n in range(7)]
    consequences = [{**base, "name": f"用人单位承担后果{n}", "bearers": ["用人单位"],
                     "polarity": "positive"} for n in range(5)]
    terms, discarded = validate_extraction(article, extraction(
        concepts=concepts, situations=situations, consequences=consequences,
    ))
    assert len(terms) == 3 + 6 + 4
    assert [(row["bucket"], row["reason"]) for row in discarded] == [
        ("concepts", "article_limit"), ("situations", "article_limit"), ("consequences", "article_limit"),
    ]


def test_fixed_procedure_list_is_enforced(article):
    base = {"paragraph": 2, "item": 1, "aliases": [], "evidence": "劳动者申请仲裁"}
    terms, discarded = validate_extraction(article, extraction(procedures=[
        {**base, "name": "劳动仲裁"}, {**base, "name": "仲裁调度"},
    ]))
    assert [term["name"] for term in terms] == ["劳动仲裁"]
    assert discarded[0]["reason"] == "unknown_procedure"


def test_seed_aligns_concepts_without_merging_other_types():
    names = [{"label": label, "name": "二倍的工资"} for label in ("Concept", "Consequence", "Situation")]
    terms, merges = normalize_seeds(names)
    assert [term["name"] for term in terms] == ["二倍工资", "二倍的工资", "二倍的工资"]
    assert merges == [{"label": "Concept", "from": "二倍的工资", "to": "二倍工资", "method": "seed"}]


class SimilarEncoder:
    def encode(self, names):
        return np.ones((len(names), 1))


def test_model_alignment_only_calls_within_type_and_records_aliases(tmp_path):
    terms = [
        {"label": "Concept", "name": "经济补偿", "aliases": []},
        {"label": "Concept", "name": "解除经济补偿", "aliases": []},
        {"label": "Consequence", "name": "解除经济补偿", "aliases": []},
    ]
    client = FakeClient({"decision": "yes", "reason": "同一概念"})
    api = CachedCalls(client, tmp_path)
    aligned, synonyms, merges, _, _ = align_terms(terms, SimilarEncoder(), api)
    assert [row["name"] for row in aligned] == ["经济补偿", "经济补偿", "解除经济补偿"]
    assert "解除经济补偿" in synonyms["经济补偿"]
    assert [entry["label"] for entry in merges] == ["Concept"]
    assert len(client.requests) == 1


def test_extraction_reuses_cache_and_omits_repealed_paragraph(article, tmp_path):
    client = FakeClient(extraction(concepts=[concept()]))
    api = CachedCalls(client, tmp_path)
    first, discarded, _ = extract_articles([article], api)
    second, _, calls = extract_articles([article], api)
    assert not discarded
    assert first == second
    assert len(client.requests) == 1 and calls[0][2]["hit"]
    assert "旧经济补偿条款" not in client.requests[0]["messages"][0]["content"]
    assert "【第2款】" in client.requests[0]["messages"][0]["content"]
    record = json.loads((tmp_path / "extract" / "law_1.json").read_text(encoding="utf-8"))
    assert len(record["prompt_hash"]) == 64
    assert record["request"]["temperature"] == 0
    assert record["request"]["thinking"] == {"type": "disabled"}


def test_retry_has_exponential_backoff_and_stops_after_three_attempts(tmp_path, monkeypatch):
    class FailingClient:
        def complete(self, request):
            raise RequestFailed("HTTP 503")

    waits = []
    monkeypatch.setattr("src.kg.api.time.sleep", waits.append)
    result = CachedCalls(FailingClient(), tmp_path).call("extract", "law:1", "test")
    assert result["failure"] == "request_failed"
    assert result["attempts"] == 3
    assert result["errors"] == ["HTTP 503"] * 3
    assert waits == [1, 2]
    assert not list(tmp_path.iterdir())


def test_invalid_response_is_cached_and_logged(tmp_path):
    client = FakeClient([])
    api = CachedCalls(client, tmp_path)
    result = api.call("extract", "law:1", "test")
    cached = api.call("extract", "law:1", "test")
    assert result["failure"] == cached["failure"] == "invalid_response_json"
    assert cached["hit"] is True
    assert len(client.requests) == 1

