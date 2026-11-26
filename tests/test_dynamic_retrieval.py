import sys
from math import log1p

import pytest

from scripts import eval_recall
from src.retrieval.dynamic import DynamicGraph
from src.retrieval.intent import IntentClassifier, fallback_prediction, parse_prediction
from src.retrieval.search import graph_rrf, rrf


def edge(kind, src, dst, **attrs):
    return {"type": kind, "src": src, "dst": dst, **attrs}


def test_parse_intent_validates_enum_and_boolean():
    result = parse_prediction({"intents": ["condition", "procedure", "condition"], "out_of_scope": False})
    assert result.intents == {"condition", "procedure"} and result.out_of_scope is False
    assert parse_prediction({"intents": [], "out_of_scope": True}).out_of_scope
    for value in ({"intents": ["other"], "out_of_scope": False},
                  {"intents": ["condition"], "out_of_scope": "false"},
                  {"intents": [["condition"]], "out_of_scope": True},
                  {"intents": [], "out_of_scope": False}):
        assert parse_prediction(value) is None


def test_intent_failure_uses_keyword_union_and_defaults():
    class FailedAPI:
        def call(self, stage, key, prompt):
            assert stage == "intent" and len(key) == 64 and "仲裁赔偿" in prompt
            return {"value": None, "attempts": 1, "failure": "billing_blocked"}

    model = IntentClassifier(FailedAPI())
    result = model.classify("我想申请劳动仲裁赔偿。")
    assert result.source == "keywords" and result.intents == {"consequence", "procedure"}
    assert model.summary()["fallbacks"] == 1 and model.summary()["billing_blocked"]
    assert fallback_prediction("请帮我看看。").intents == {"condition"}
    assert fallback_prediction("我的期权行权协议可以吗？").out_of_scope


def test_layering_uses_confidence_and_hybrid_rank_and_keeps_provenance():
    ids = ["s", "bridge", "mid", "c2", "c1", "strong", "sanction", "ignore"]
    graph = DynamicGraph([
        edge("CITES", "s", "c1"), edge("CITES", "c2", "s"),
        edge("ELABORATES", "s", "mid", confidence=0.65),
        edge("ELABORATES", "strong", "s", confidence=0.97),
        edge("SANCTIONS", "s", "sanction", confidence=1.0),
        edge("ABOUT", "s", "n"), edge("ABOUT", "bridge", "n"),
        edge("CONTAINS", "s", "ignore"),
    ], set(ids))
    expansion = graph.expand(ids, {"definition"}, seeds=1)
    assert list(expansion) == ["c2", "c1", "strong", "mid", "bridge"]
    assert expansion["strong"][0]["paths"] == [{"layer": 2, "relation": "ELABORATES", "score": 0.97}]
    assert expansion["bridge"][0]["seed_id"] == "s"
    assert "sanction" in graph.expand(ids, {"consequence"}, seeds=1)


def test_max_path_score_and_no_layer_ablation_accumulation():
    ids = ["s", "strong", "weak", "a", "b"]
    graph = DynamicGraph([
        edge("ABOUT", "s", "big1"), edge("ABOUT", "weak", "big1"), edge("ABOUT", "a", "big1"),
        edge("ABOUT", "s", "big2"), edge("ABOUT", "weak", "big2"), edge("ABOUT", "b", "big2"),
        edge("ABOUT", "s", "small"), edge("ABOUT", "strong", "small"),
    ], set(ids))
    dynamic = graph.expand(ids, {"calculation"}, seeds=1, per_seed=2)
    flat = graph.expand(ids, {"calculation"}, seeds=1, per_seed=2, flat=True)
    assert list(dynamic) == ["strong", "weak"] and list(flat) == ["weak", "strong"]
    assert dynamic["weak"][0]["score"] == pytest.approx(1 / log1p(3))
    assert flat["weak"][0]["score"] == pytest.approx(2 / log1p(3))


def test_degree_and_next_step_check_both_ends_and_use_destination_score():
    ids = ["s", "a", "b", "target", "hidden", "start", "other"]
    graph = DynamicGraph([
        edge("GOVERNS", "s", "wide"), edge("GOVERNS", "a", "wide"), edge("GOVERNS", "b", "wide"),
        edge("GOVERNS", "s", "small"), edge("GOVERNS", "target", "target_node"),
        edge("GOVERNS", "hidden", "hidden_node"),
        edge("GOVERNS", "start", "occupied"), edge("GOVERNS", "other", "occupied"),
        edge("GOVERNS", "a", "occupied"),
        edge("NEXT_STEP", "wide", "hidden_node"), edge("NEXT_STEP", "small", "target_node"),
        edge("NEXT_STEP", "small", "occupied"), edge("NEXT_STEP", "hidden_node", "small"),
    ], set(ids))
    limited = graph.expand(ids, {"procedure"}, seeds=1, degree_cap=2)
    unrestricted = graph.expand(ids, {"procedure"}, seeds=1, degree_cap=None)
    assert list(limited) == ["target"]
    path = limited["target"][0]["paths"][0]
    assert (path["relation"], path["source_node"], path["node"], path["degree"]) == (
        "NEXT_STEP", "small", "target_node", 1,
    )
    assert path["score"] == pytest.approx(1 / log1p(1))
    assert {"hidden", "start"} <= set(unrestricted)


def test_definition_priority_and_merge_favor_best_layer():
    ids = ["s", "t", "plain", "defined", "direct"]
    graph = DynamicGraph([
        edge("ABOUT", "s", "c"), edge("ABOUT", "plain", "c", role="main"),
        edge("ABOUT", "defined", "c", role="define"), edge("ABOUT", "direct", "c", role="main"),
        edge("CITES", "t", "direct"),
    ], set(ids))
    assert list(graph.expand(ids, {"definition"}, seeds=1))[:2] == ["defined", "plain"]
    assert list(graph.expand(ids, {"calculation"}, seeds=1))[:2] == ["plain", "defined"]
    wider = DynamicGraph([
        edge("ABOUT", "s", "big"), edge("ABOUT", "defined", "big", role="define"),
        edge("ABOUT", "direct", "big", role="main"),
        edge("ABOUT", "s", "small"), edge("ABOUT", "plain", "small", role="main"),
    ], set(ids))
    assert list(wider.expand(ids, {"definition"}, seeds=1))[:2] == ["defined", "plain"]
    assert list(wider.expand(ids, {"calculation"}, seeds=1))[:2] == ["plain", "defined"]
    combined = graph.expand(ids, {"definition"}, seeds=2)
    assert next(iter(combined)) == "direct"
    assert [(row["seed_id"], row["layer"]) for row in combined["direct"]] == [("t", 1), ("s", 3)]


def test_supersedes_moves_only_existing_old_top_k_articles():
    ids = ["s", "old", "other", "new", "outside"]
    graph = DynamicGraph([
        edge("SUPERSEDES", "new", "old"), edge("SUPERSEDES", "outside", "other"),
    ], set(ids))
    rows = [{"id": key} for key in ids]
    assert not graph.expand(ids, {"condition"}, seeds=5)
    adjusted = graph.apply_supersedes(rows, 4)
    assert [row["id"] for row in adjusted] == ["s", "other", "new", "old", "outside"]
    assert adjusted[3]["superseded_by"] == ["new"]
    assert graph.apply_supersedes(rows, 3) == rows


def test_split_defaults_to_tune_and_protects_test_and_all(monkeypatch):
    rows = [{"split": "tune", "qid": "T"}, {"split": "test", "qid": "H"}]
    assert eval_recall.select_split(rows) == rows[:1]
    assert eval_recall.select_split(rows, "test", True) == rows[1:]
    assert eval_recall.select_split(rows, "all", True) == rows
    with pytest.raises(ValueError, match="confirm-test"):
        eval_recall.select_split(rows, "all")

    def unexpected_read(*args):
        pytest.fail("guard should run before the file is read")

    monkeypatch.setattr(eval_recall, "read_jsonl", unexpected_read)
    monkeypatch.setattr(sys, "argv", ["eval_recall.py", "--split", "test"])
    with pytest.raises(SystemExit) as error:
        eval_recall.main()
    assert error.value.code == 2


def test_citation_baseline_quota_is_opt_in():
    ids = ["s", "a", "b", "c"]
    rows = [{"seed_id": "s", "id": key, "edge": {}} for key in ids[1:]]
    hybrid = rrf(ids, ids)
    legacy = graph_rrf(ids, ids, hybrid, rows, ["s"])
    limited = graph_rrf(ids, ids, hybrid, rows, ["s"], per_seed=2)
    assert sum("expansions" in row for row in legacy) == 3
    assert [row["id"] for row in limited if "expansions" in row] == ["a", "b"]


def test_budget_keeps_all_citations_and_limits_other_layers_per_question():
    ids = ["s1", "s2", "c1", "c2", "c3", "c4", "c5", "c6", "e1", "e2", "e3", "b1", "dup"]
    graph = DynamicGraph([
        *(edge("CITES", "s1", target) for target in ("c1", "c2", "c3", "c4", "c5", "c6")),
        edge("CITES", "s2", "dup"),
        edge("ELABORATES", "s1", "e1", confidence=0.7), edge("ELABORATES", "s2", "e2", confidence=0.9),
        edge("ELABORATES", "s1", "e3", confidence=0.8), edge("ELABORATES", "s1", "dup", confidence=0.99),
        edge("ABOUT", "s2", "n"), edge("ABOUT", "b1", "n"),
    ], set(ids))
    legacy = graph.expand(ids, {"calculation"}, seeds=2)
    assert sum(row[0]["layer"] == 1 for row in legacy.values()) == 6
    budgeted = graph.expand(ids, {"calculation"}, seeds=2, budget=2)
    # 第 1 层不受每种子配额限制；dup 已在第 1 层，不占第 2、3 层名额。
    assert list(budgeted) == ["c1", "c2", "c3", "c4", "c5", "c6", "dup", "e2", "e3"]
    assert [row["layer"] for row in budgeted["dup"]] == [1, 2]
    assert list(graph.expand(ids, {"calculation"}, seeds=2, budget=0))[-1] == "dup"
    assert len(graph.expand(ids, {"calculation"}, seeds=2, budget=2, flat=True)) == 9
    assert "b1" in graph.expand(ids, {"calculation"}, seeds=2, budget=4)


def test_budget_mode_wiring_and_zero_budget_matches_citation_order():
    from src.retrieval.dynamic import DYNAMIC_MODE, NO_BUDGET_MODE
    ids = ["s", "t", "a", "b", "c", "x", "y"]
    graph = DynamicGraph([
        edge("CITES", "t", "a"), edge("CITES", "s", "c"), edge("CITES", "s", "b"),
        edge("ELABORATES", "s", "x", confidence=0.9), edge("ELABORATES", "t", "y", confidence=0.95),
    ], set(ids))
    assert list(graph.expand(ids, {"condition"}, seeds=2, budget=0)) == ["b", "c", "a"]
    assert list(graph.expand_mode(ids, {"condition"}, DYNAMIC_MODE, seeds=2, budget=1)) == ["b", "c", "a", "y"]
    assert set(graph.expand_mode(ids, {"condition"}, NO_BUDGET_MODE, seeds=2, budget=1)) == set(ids) - {"s", "t"}


def test_order_by_hybrid_keeps_top_k_set_and_sorts_by_hybrid_rank():
    from src.retrieval.search import order_by_hybrid
    ranking = [{"id": key} for key in ("x", "c", "a", "y", "b", "z")]
    ordered = order_by_hybrid(ranking, ["a", "b", "c", "d", "x"], k=4)
    assert [row["id"] for row in ordered] == ["a", "c", "x", "y", "b", "z"]
    assert {row["id"] for row in ordered[:4]} == {row["id"] for row in ranking[:4]}
    assert ordered[4:] == ranking[4:]


def test_dynamic_rrf_order_switch_matches_v02_and_runs_before_supersedes():
    from src.retrieval.dynamic import DYNAMIC_MODE
    from src.retrieval.search import SearchEngine
    ids = ["s", "a", "b", "c", "new", "old", "x"]
    graph = DynamicGraph([
        edge("CITES", "s", "x"), edge("CITES", "s", "old"), edge("SUPERSEDES", "new", "old"),
    ], set(ids))
    bm25, vector = ids[:6], ["a", "s", "old", "b", "c", "new"]
    hybrid = rrf(bm25, vector)
    engine = SearchEngine.__new__(SearchEngine)
    v02 = engine.dynamic_rrf((bm25, vector), hybrid, graph, {"condition"}, DYNAMIC_MODE, k=6,
                             hybrid_order=False)
    provenance = graph.expand_mode([row["id"] for row in hybrid], {"condition"}, DYNAMIC_MODE)
    manual = rrf(bm25, vector, graph_ids=provenance)
    manual = [{**row, "expansions": provenance[row["id"]]} if row["id"] in provenance else row for row in manual]
    assert v02 == graph.apply_supersedes(manual, 6)
    v03 = engine.dynamic_rrf((bm25, vector), hybrid, graph, {"condition"}, DYNAMIC_MODE, k=6)
    assert {row["id"] for row in v03[:6]} == {row["id"] for row in v02[:6]}
    position = {row["id"]: rank for rank, row in enumerate(hybrid)}
    assert position["old"] < position["new"]
    # 先按混合名次重排，再做 SUPERSEDES 后处理：旧条文仍被移到前 K 末尾。
    assert v03[5]["id"] == "old" and v03[5]["superseded_by"] == ["new"]
    head = [row["id"] for row in v03[:5]]
    assert head == sorted(head, key=position.__getitem__)
