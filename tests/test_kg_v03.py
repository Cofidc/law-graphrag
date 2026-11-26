import numpy as np
import pytest

from src.kg.align import QUERY_ALIASES, comparison_name, strict_name
from src.kg.api import CachedCalls
from src.kg.article_pairs import candidate_pairs, validate_verdict
from src.kg.connectivity import check_questions
from src.kg.extraction import ExistingNames, normalize_number, validate_extraction
from src.kg.output import degree_stats


@pytest.mark.parametrize(("value", "field", "expected"), [
    ("（一）", "item", 1), ("(三)", "item", 3), ("第1款", "paragraph", 1),
    ("第十二项", "item", 12), ("第三款第二项", "paragraph", "第三款第二项"),
])
def test_number_formats(value, field, expected):
    assert normalize_number(value, field) == expected


def extracted(article, **fields):
    value = {"concepts": [], "situations": [], "consequences": [], "procedures": [], **fields}
    normalized = []
    accepted, dropped = validate_extraction(article, value, normalized)
    return accepted, dropped, normalized


def test_locators_normalize_before_validation():
    text = "第一条 标题\n（一）用人单位支付工资。"
    article = {"id": "x:1", "status": "valid", "text": text,
               "paragraphs": [{"no": 1, "text": "标题", "items": ["（一）用人单位支付工资。"], "status": "valid"}]}
    terms, discarded, normalized = extracted(article, consequences=[{
        "name": "用人单位支付工资", "paragraph": "第1款", "item": "（一）",
        "evidence": "用人单位支付工资", "bearers": ["用人单位"], "polarity": "positive",
    }])
    assert not discarded
    assert [(row["field"], row["after"]) for row in normalized] == [("paragraph", 1), ("item", 1)]
    assert terms[0]["paragraph"] == terms[0]["item"] == 1


@pytest.mark.parametrize(("name", "reason"), [
    ("不得认定为工伤", "negative_consequence_name"),
    ("人民法院依法予以支持", "vague_consequence_name"),
    ("用人单位承担法律责任", "vague_consequence_name"),
])
def test_invalid_consequence_names(name, reason):
    article = {"id": "x:1", "text": name, "status": "valid", "paragraphs": [
        {"no": 1, "text": name, "items": [], "status": "valid"},
    ]}
    terms, discarded, _ = extracted(article, consequences=[{
        "name": name, "paragraph": 1, "evidence": name, "bearers": ["其他"], "polarity": "positive",
    }])
    assert not terms and discarded[0]["reason"] == reason


def test_affirmative_consequence_can_carry_negative_polarity():
    text = "不得认定为工伤。"
    article = {"id": "x:1", "text": text, "status": "valid", "paragraphs": [
        {"no": 1, "text": text, "items": [], "status": "valid"},
    ]}
    terms, discarded, _ = extracted(article, consequences=[{
        "name": "认定为工伤", "paragraph": 1, "evidence": text, "bearers": ["其他"], "polarity": "negative",
    }])
    assert not discarded and terms[0]["polarity"] == "negative"


def test_guard_on_same_law_elaboration_but_no_evidence_required():
    a = {"id": "x:1", "slug": "x", "status": "valid"}
    b = {"id": "x:2", "slug": "x", "status": "valid"}
    value = {"relation": "SANCTIONS", "direction": "B->A", "reason": "罚则", "confidence": 0.7}
    edge, outcome = validate_verdict(a, b, value)
    assert outcome == "accepted" and (edge["src"], edge["dst"]) == ("x:2", "x:1")
    assert "evidence" not in edge and "paragraph" not in edge
    assert validate_verdict(a, b, {**value, "relation": "ELABORATES"}) == (None, "elaborates_same_law")
    assert validate_verdict(a, b, {**value, "relation": "SUPERSEDES"}) == (None, "missing_scope")
    assert validate_verdict(a, b, {**value, "confidence": 0.69}) == (None, "low_confidence")
    assert validate_verdict(a, b, {**value, "direction": "X->Y"}) == (None, "invalid_verdict")
    assert validate_verdict(a, {**b, "status": "repealed"}, value) == (None, "repealed_endpoint")


def test_candidate_routes_exclude_references_and_deduplicate():
    a = {"id": "a:1", "slug": "a", "chapter": "第五章 法律责任"}
    local = {"id": "a:2", "slug": "a", "chapter": None}
    other = {"id": "b:1", "slug": "b", "chapter": None}
    cited = {"id": "b:2", "slug": "b", "chapter": None}
    docs = [a, local, other, cited]
    vectors = {article["id"]: np.ones(1) for article in docs}
    pairs = candidate_pairs(docs, [a, other], [{"src": "b:2", "dst": "a:1", "resolved": True}], vectors)
    by_ids = {frozenset((left["id"], right["id"])): paths for left, right, paths in pairs}
    assert by_ids[frozenset(("a:1", "b:1"))] == [
        {"route": "cross", "seed": "a:1", "rank": 1, "similarity": 1},
        {"route": "liability", "seed": "a:1", "rank": 2, "similarity": 1},
        {"route": "cross", "seed": "b:1", "rank": 1, "similarity": 1},
    ]
    assert frozenset(("a:1", "b:2")) not in by_ids
    assert by_ids[frozenset(("a:1", "a:2"))][0]["route"] == "liability"


def test_degree_counts_distinct_articles_and_keeps_zero_degree():
    nodes = {"Concept:x": {"label": "Concept", "name": "x"},
             "Procedure:y": {"label": "Procedure", "name": "y"}}
    def edge(src):
        return {"type": "ABOUT", "src": src, "dst": "Concept:x"}
    report = degree_stats(nodes, [edge("a:1"), edge("a:1"), edge("a:2")])
    assert report["distribution"] == {0: 1, 2: 1}
    assert report["bridge_nodes"] == 1 and report["bridge_rate"] == 0.5


def test_paths_include_shared_concept_and_exclude_supersedes_and_contains():
    questions = [{"qid": "C", "gold_articles": ["a:1", "a:2", "b:1"]}]
    cites = [{"src": "a:2", "dst": "b:1", "resolved": True}]
    edges = [
        {"src": "a:1", "dst": "Concept:x", "type": "ABOUT"},
        {"src": "a:2", "dst": "Concept:x", "type": "ABOUT"},
        {"src": "a:1", "dst": "b:1", "type": "SUPERSEDES"},
        {"src": "Law:a", "dst": "a:1", "type": "CONTAINS"},
    ]
    first, second, third = check_questions(questions, cites, edges)[0]["pairs"]
    assert not first["cites"] and len(first["graph"][0]) == 2
    assert not second["graph"]
    assert third["cites"] == third["graph"]


def test_query_aliases_do_not_align_and_template_words_strip():
    assert "补偿金" in QUERY_ALIASES["经济补偿"]
    assert strict_name("Concept", "补偿金") == "补偿金"
    assert strict_name("Concept", "两倍的工资", "二倍的工资") == "两倍的工资"
    assert comparison_name("用人单位应当支付经济补偿") == "支付经济补偿"


def test_existing_names_are_top_15_per_type():
    class Encoder:
        def encode(self, names):
            return [np.array([int(name[1:])]) for name in names]

    names = ExistingNames({"a:1": np.ones(1)}, Encoder())
    names.update([{"label": "Concept", "name": f"名{i}"} for i in range(20)])
    assert names.nearest("a:1")["Concept"] == [f"名{i}" for i in range(19, 4, -1)]


def test_prompt_cache_versions_are_preserved(tmp_path):
    class FakeClient:
        def complete(self, request):
            return {"choices": [{"message": {"content": "{}"}}]}

    api = CachedCalls(FakeClient(), tmp_path)
    assert not api.call("extract", "a:1", "first")["hit"]
    assert not api.call("extract", "a:1", "second")["hit"]
    assert api.call("extract", "a:1", "second")["hit"]
    assert api.call("extract", "a:1", "first")["hit"]
    assert len(list((tmp_path / "extract").glob("*.json"))) == 2
