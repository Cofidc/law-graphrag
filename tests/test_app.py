import json
import os

import pytest
from fastapi.testclient import TestClient

from scripts.run_stage4 import load_saved_evidence
from src.app.main import NOT_BUILT, create_app
from src.app.service import GENERATION_CACHE, RECORDED_ANSWERS, TESTSET, QAService
from src.app.subgraph import SubgraphBuilder
from src.generation.answer import generate_answer
from src.generation.evidence import Corpus
from src.generation.llm import StreamClient
from src.generation.stream import sentence_citations, stream_answer
from src.retrieval.corpus import read_jsonl
from src.retrieval.dynamic import DynamicGraph
from src.retrieval.graph import DATA

TUNE_ANSWERS = DATA / "eval" / "tune_stage4" / "v4" / "answers.jsonl"


@pytest.mark.parametrize(
    "answers,qid,group,kind,regenerated",
    [
        (TUNE_ANSWERS, "C01", "D", "partial", False),
        (TUNE_ANSWERS, "C02", "D", "answer", False),
        (RECORDED_ANSWERS, "N011", "D", "answer", False),
        (RECORDED_ANSWERS, "N081", "D", "refusal", False),
        (RECORDED_ANSWERS, "N018", "C", "refusal", True),
    ],
    ids=["tune-C01", "tune-C02", "test-N011", "test-N081", "test-N018-retry"],
)
def test_cached_stream_matches_batch(answers, qid, group, kind, regenerated):
    row = next(r for r in read_jsonl(answers)
               if (r["qid"], r["group"], r["context"]) == (qid, group, "F"))
    question = next(r["question"].strip() for r in read_jsonl(TESTSET) if r["qid"] == qid)
    intent = next(r["intent"]["intents"] for r in read_jsonl(answers.with_name("retrieval.jsonl"))
                  if r["qid"] == qid)
    client = StreamClient(None, GENERATION_CACHE, allow_network=False)
    args = question, intent, row["evidence"], Corpus(), client
    batch = generate_answer(*args)
    events = list(stream_answer(*args, speed=0))
    assert events[-1][0] == "done"
    done = events[-1][1]
    for field in ("final_text", "regenerated", "failed"):
        assert done[field] == batch[field] == row["answer"][field]
    assert done["kind"] == batch["answer_kind"] == kind
    assert done["regenerated"] is regenerated
    assert done["cache_hit"] is True
    assert done["history_id"] is None
    assert 0 <= done["first_sentence_seconds"] <= done["total_seconds"]
    assert [name for name, _ in events if name == "reset"] == (["reset"] if regenerated else [])


def test_sentence_citation_spans():
    text = "𠮷[2、5]，乙[2-4]。"
    numbering = ["ldf:1", "ldf:2", "ldf:3", "ldf:4", "ldf:5"]
    actual = sentence_citations(text, Corpus(), numbering)
    assert actual == [
        {"n": n, "id": numbering[n - 1], "start": start, "end": end}
        for ns, start, end in [([2, 5], 2, 7), ([2, 3, 4], 9, 14)]
        for n in ns
    ]


def test_retry_failure_replaces_partial_output():
    class InvalidClient:
        def generate(self, stage, messages):
            text = "先说明[1]。无效引用[99]。"
            return {"text": text, "chunks": [(text, 0)]}

        def stream(self, stage, messages, *, speed, cancel, info):
            yield from self.generate(stage, messages)["chunks"]

    args = "问题", ["condition"], ["ldhtf:39"], Corpus(), InvalidClient()
    expected = generate_answer(*args)
    events = list(stream_answer(*args, speed=0))
    assert [name for name, _ in events] == ["sentence", "reset", "sentence", "reset", "sentence", "done"]
    assert events[-1][1]["failed"] is expected["failed"] is True
    assert events[-1][1]["kind"] == expected["answer_kind"] == "refusal"
    assert events[-2][1]["text"] == events[-1][1]["final_text"] == expected["final_text"]


@pytest.mark.skipif(os.getenv("SKIP_APP_RETRIEVAL") == "1", reason="跳过本地 bge-m3 检索对照")
def test_online_retrieval_matches_saved_d_and_examples(monkeypatch, capsys, tmp_path):
    monkeypatch.setenv("HF_HUB_OFFLINE", "1")
    service = QAService(offline=True, replay_speed=0)
    try:
        saved = load_saved_evidence("test")
        questions = [q for q in service.questions.values() if q["split"] == "test"]
        assert len(questions) == len(saved) == 80
        different_sets, different_orders = [], []
        for q in questions:
            actual = [row["id"] for row in service.retrieve(q["question"].strip())["top"]]
            expected = saved[q["qid"]]["groups"]["D"]
            if set(actual) != set(expected):
                different_sets.append(q["qid"])
            if actual != expected:
                different_orders.append(q["qid"])
        assert different_sets == []
        assert sorted(different_orders) == ["N030", "N090"]
        assert service.self_check()[0]
        assert capsys.readouterr().out.count("证据顺序一致 · 生成缓存命中") == 8
        with TestClient(create_app(service, db_path=tmp_path / "examples.db", demo_user=False)) as client:
            response = client.get("/api/examples")
        assert response.status_code == 200
        examples = response.json()
        assert [(e["qid"], e["title"], e["group"]) for e in examples] == [
            ("N011", "怀孕八个月被排夜班", "单条法条"),
            ("N016", "竞业限制管谁、管多久", "单条法条"),
            ("N029", "员工手册能否作为辞退依据", "跨条推理"),
            ("N024", "新员工拒签合同能否辞退", "跨条推理"),
            ("N057", "仲裁受理与裁决期限", "程序问题"),
            ("N081", "上海最低工资是多少", "证据不足（应拒答）"),
            ("N018", "抢救 30 小时后去世算工伤吗", "局限示例"),
            ("N023", "抢救一天一夜后去世算工伤吗", "局限示例"),
        ]
        assert [e["qid"] for e in examples if e.get("limitation")] == ["N018", "N023"]
        for example in examples:
            original = service.questions[example["qid"]]
            assert (example["question"], example["type"]) == (original["question"], original["type"])
    finally:
        service.close()


def test_subgraph_direct_direction_deduplication_and_next_step():
    edges = [
        {"src": "b", "dst": "a", "type": "CITES"},
        {"src": "b", "dst": "a", "type": "CITES"},
        {"src": "a", "dst": "b", "type": "CITES"},
        {"src": "b", "dst": "a", "type": "SUPERSEDES"},
        {"src": "c", "dst": "a", "type": "SANCTIONS"},
        {"src": "a", "dst": "Procedure:one", "type": "GOVERNS"},
        {"src": "c", "dst": "Procedure:two", "type": "GOVERNS"},
        {"src": "Procedure:one", "dst": "Procedure:two", "type": "NEXT_STEP"},
        {"src": "a", "dst": "outside", "type": "CITES"},
    ]
    named_nodes = {f"Procedure:{k}": {"label": "Procedure", "name": name}
                   for k, name in [("one", "第一步"), ("two", "第二步")]}
    builder = SubgraphBuilder(edges, named_nodes, str, seeds=1)
    graph = DynamicGraph(edges, {"a", "b", "c", "outside"})
    paths_b = [{"layer": 1, "relation": "CITES"}]
    paths_c = [{"layer": 3, "relation": "NEXT_STEP", "target_relation": "GOVERNS",
                "source_node": "Procedure:one", "node": "Procedure:two"}]
    weaker_path = {"layer": 3, "relation": "ABOUT", "node": "Concept:weaker"}
    top = [
        {"id": "b", "expansions": [{"seed_id": "a", "layer": 1, "paths": paths_b + [weaker_path]}]},
        {"id": "c", "expansions": [{"seed_id": "a", "layer": 3, "paths": paths_c},
                                  {"seed_id": "b", "layer": 3, "paths": [weaker_path]}]},
        {"id": "a", "superseded_by": ["b"]},
    ]
    hybrid = ["a", "b", "outside", "c"]
    evidence = builder.evidence(top, hybrid)
    assert [row["role"] for row in evidence] == ["hybrid", "hybrid", "demoted"]
    assert builder.control(graph, hybrid, evidence) == {
        "seeds": 1, "degree_cap": 20, "budget": 1, "candidates": 3,
        "filtered_by_degree": 0, "expanded_in": 0,
    }
    result = builder.graph(top, evidence)
    nodes = {row["id"]: row for row in result["nodes"]}
    assert set(nodes) == {"a", "b", "c", *named_nodes}
    assert len(nodes) == len(result["nodes"])
    assert nodes["Procedure:two"]["name"] == "第二步"
    actual = {(e["source"], e["target"], e["relation"], e["style"]) for e in result["edges"]}
    assert len(actual) == len(result["edges"])
    assert actual == {
        ("b", "a", "CITES", "path"), ("b", "a", "SUPERSEDES", "supersedes"),
        ("a", "b", "CITES", "direct"),
        ("c", "a", "SANCTIONS", "direct"), ("a", "Procedure:one", "GOVERNS", "path"),
        ("Procedure:one", "Procedure:two", "NEXT_STEP", "path"),
        ("c", "Procedure:two", "GOVERNS", "path"),
    }


def read_events(response):
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    events = []
    for block in response.text.strip().split("\n\n"):
        event, data = block.split("\n", 1)
        events.append((event.removeprefix("event: "), json.loads(data.removeprefix("data: "))))
    return events


class StubService:
    def ask(self, question, *, cancel, started):
        assert question == "问题"
        yield "retrieval", {"evidence": []}
        yield "graph", {"nodes": [], "edges": []}
        yield "sentence", {"text": "旧句。", "citations": []}
        yield "reset", {"reason": "citation_check_failed", "invalid": ["[99]"]}
        yield "sentence", {"text": "新句。", "citations": []}
        yield "done", {"kind": "answer", "final_text": "新句。", "regenerated": True, "failed": False,
                       "first_sentence_seconds": 0.01, "total_seconds": 0.02, "cache_hit": True, "history_id": None}


def test_login_history_and_anonymous_ask(tmp_path):
    app = create_app(StubService(), db_path=tmp_path / "app.db", static_dir=None)
    with TestClient(app) as client:
        assert NOT_BUILT in client.get("/").text
        assert client.get("/api/me").status_code == client.get("/api/history").status_code == 401
        events = read_events(client.post("/api/ask", json={"question": " 问题 "}))
        assert [name for name, _ in events] == ["retrieval", "graph", "sentence", "reset", "sentence", "done"]
        assert events[-1][1]["history_id"] is None
        demo = {"username": "demo", "password": "demo123"}
        assert client.post("/api/login", json={**demo, "password": "wrong"}).status_code == 401
        response = client.post("/api/login", json=demo)
        assert response.json() == {"username": "demo"}
        assert "HttpOnly" in response.headers["set-cookie"]
        assert client.get("/api/me").json() == {"username": "demo"}
        assert client.get("/api/history").json() == []

        completed = dict(read_events(client.post("/api/ask", json={"question": "问题"})))
        history_id = completed["done"]["history_id"]
        path = f"/api/history/{history_id}"
        created = client.get("/api/history").json()
        assert created == [{"id": history_id, "question": "问题", "kind": "answer",
                            "created_at": created[0]["created_at"]}]
        assert client.get(path).json() == {
            "id": history_id, "question": "问题", "created_at": created[0]["created_at"],
            "result": {"retrieval": completed["retrieval"], "graph": completed["graph"],
                       "sentences": [completed["sentence"]], "done": completed["done"]},
        }
        assert client.post("/api/logout").status_code == 200
        assert client.get("/api/me").status_code == 401
        other = {"username": "other", "password": "secret123"}
        assert client.post("/api/register", json=other).json() == {"username": "other"}
        assert client.post("/api/register", json=other).status_code == 409
        assert client.get("/api/history").json() == []
        assert client.get(path).status_code == client.delete(path).status_code == 404
        assert client.post("/api/login", json=demo).status_code == 200
        assert client.delete(path).status_code == 200
        assert client.get("/api/history").json() == []
