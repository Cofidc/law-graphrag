import json

import pytest

from src.generation.answer import REFUSAL_PREFIX, generate_answer, is_refusal, run_checked
from src.generation.citations import SentenceBuffer, check_sentence, cited_ids, extract_citations, split_sentences
from src.generation.evidence import Corpus, RelationGraph, chinese_number
from src.generation.grade import parse_grade
from src.generation.refusal import final_refused, pre_refuse


def article(law_id, number, law="中华人民共和国劳动合同法", short="劳动合同法", status="valid", paragraphs=None):
    slug = law_id
    return {"id": f"{slug}:{number}", "slug": slug, "law": law, "law_short": short, "article_no": number,
            "cite": f"《{short}》第{number}条", "status": status,
            "paragraphs": paragraphs or [{"no": 1, "text": f"{short}第{number}条正文。", "items": [], "status": status}]}


@pytest.fixture
def data(tmp_path):
    rows = [article("ldhtf", n) for n in (10, 39, 47, 87, 40)]
    rows.append(article("ldf", 25, law="中华人民共和国劳动法", short="劳动法"))
    rows.append(article("jieshi1", 32, law="最高人民法院关于审理劳动争议案件适用法律问题的解释（一）",
                        short="劳动争议解释（一）", status="partially_repealed", paragraphs=[
                            {"no": 1, "text": "已废止款。", "items": [], "status": "repealed"},
                            {"no": 2, "text": "有效款。", "items": ["（一）项"], "status": "valid"}]))
    rows.append(article("ldf", 99, law="中华人民共和国劳动法", short="劳动法", status="repealed"))
    (tmp_path / "kg").mkdir()
    write = lambda name, items: (tmp_path / name).write_text(
        "".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items), encoding="utf-8")
    write("articles.jsonl", rows)
    write("edges_refs.jsonl", [{"src": "ldhtf:87", "dst": "ldhtf:47", "resolved": True},
                               {"src": "ldhtf:87", "dst": "ldhtf:47", "resolved": True},
                               {"src": "ldhtf:10", "dst": "ldf:99", "resolved": False}])
    nodes = [{"id": f"Situation:s{i}", "label": "Situation", "name": f"情形{i}"} for i in range(4)]
    nodes += [{"id": "Concept:wide", "label": "Concept", "name": "宽泛概念"},
              {"id": "Procedure:p", "label": "Procedure", "name": "程序"}]
    edges = [{"type": "SUPERSEDES", "src": "ldhtf:39", "dst": "ldf:25"},
             {"type": "SANCTIONS", "src": "ldhtf:87", "dst": "ldhtf:39"},
             {"type": "ELABORATES", "src": "ldhtf:40", "dst": "ldhtf:10"},
             {"type": "GOVERNS", "src": "ldhtf:39", "dst": "Procedure:p"},
             {"type": "GOVERNS", "src": "ldf:25", "dst": "Procedure:p"}]
    for i in range(3):  # ldhtf:39 与 ldf:25 共享 3 个情形节点（度数 2、2、3）
        edges += [{"type": "APPLIES_WHEN", "src": "ldhtf:39", "dst": f"Situation:s{i}"},
                  {"type": "APPLIES_WHEN", "src": "ldf:25", "dst": f"Situation:s{i}"}]
    edges.append({"type": "APPLIES_WHEN", "src": "ldhtf:47", "dst": "Situation:s2"})
    edges += [{"type": "ABOUT", "src": src, "dst": "Concept:wide"} for src in ("ldhtf:39", "ldf:25")]
    write("kg/edges.jsonl", edges)
    write("kg/nodes.jsonl", nodes)
    return tmp_path


def test_chinese_numbers_and_law_name_resolution(data):
    assert [chinese_number(x) for x in ("三十九", "一百零二", "十", "二十", "47", "壹")] == [39, 102, 10, 20, 47, None]
    corpus = Corpus(data)
    assert corpus.resolve("中华人民共和国劳动合同法", "三十九") == "ldhtf:39"
    assert corpus.resolve("劳动争议解释(一)", "三十二") == "jieshi1:32"
    assert corpus.resolve("工资支付暂行规定", "十二") is None
    assert corpus.resolve("劳动合同法", "一百") is None


def test_extract_both_citation_forms(data):
    corpus = Corpus(data)
    found = extract_citations("应支付赔偿金[ldhtf:87]，见【ldhtf:47, ldf:25】及《劳动合同法》第三十九条、"
                              "《工资支付暂行规定》第十二条和[xx:1]。", corpus)
    assert [(c.raw, c.article_id, c.form) for c in found] == [
        ("ldhtf:87", "ldhtf:87", "bracket"), ("ldhtf:47", "ldhtf:47", "bracket"), ("ldf:25", "ldf:25", "bracket"),
        ("xx:1", None, "bracket"), ("《劳动合同法》第三十九条", "ldhtf:39", "law"),
        ("《工资支付暂行规定》第十二条", None, "law")]
    assert cited_ids("甲[ldhtf:87]。乙《劳动合同法》第八十七条。丙《某法》第一条。", corpus) == ["ldhtf:87", "?《某法》第一条"]


def test_sentence_check_rules(data):
    corpus = Corpus(data)
    allowed = {"ldhtf:39", "jieshi1:32", "ldf:99"}
    assert check_sentence("可以解除[ldhtf:39]。", allowed, corpus).ok
    assert check_sentence("没有引用的句子。", allowed, corpus).ok
    assert check_sentence("部分失效的条文仍可引用[jieshi1:32]。", allowed, corpus).ok
    assert not check_sentence("不在证据中[ldhtf:87]。", allowed, corpus).ok
    assert not check_sentence("整条失效[ldf:99]。", allowed, corpus).ok
    assert not check_sentence("证据外法规《工资支付暂行规定》第十二条。", allowed, corpus).ok
    assert corpus.valid_text("jieshi1:32") == "有效款。\n（一）项"


def test_sentence_buffer_streams_across_chunks():
    buffer = SentenceBuffer()
    assert buffer.feed("结论：可以") == []
    assert buffer.feed("解除[ldhtf:39]。理由") == ["结论：可以解除[ldhtf:39]。"]
    assert buffer.feed("一；理由二\n三") == ["理由一；", "理由二\n"]
    assert buffer.flush() == ["三"]
    assert split_sentences("甲。\n\n乙！丙") == ["甲。", "乙！", "丙"]


class FakeClient:
    def __init__(self, *texts):
        self.texts = list(texts)
        self.prompts = []

    def generate(self, stage, messages):
        self.prompts.append((stage, messages[0]["content"]))
        text = self.texts.pop(0)
        chunks = [[piece, 0.5 * (i + 1)] for i, piece in enumerate(text.split("|"))]
        return {"chunks": chunks, "text": "".join(c for c, _ in chunks)}


def test_checked_generation_passes_without_retry(data):
    corpus = Corpus(data)
    client = FakeClient("可以解除[ldhtf:39]。|赔偿金见[ldhtf:87]。")
    record = generate_answer("问题", ["condition"], ["ldhtf:39", "ldhtf:87"], corpus, client)
    assert not record["regenerated"] and not record["failed"] and len(client.prompts) == 1
    assert record["first_sentence_seconds"] == 0.5 and record["generation_seconds"] == 1.0
    assert record["final_citations"] == ["ldhtf:39", "ldhtf:87"]
    assert "先判断是否合法或是否成立" in client.prompts[0][1]


def test_invalid_citation_triggers_one_retry_with_allowed_ids(data):
    corpus = Corpus(data)
    client = FakeClient("可以解除[ldhtf:39]。|还应按[ldhtf:47]计算。", "可以解除[ldhtf:39]。")
    record = generate_answer("问题", [], ["ldhtf:39"], corpus, client, numbered=False)
    assert record["regenerated"] and not record["failed"]
    assert record["first_failure"]["invalid"] == ["ldhtf:47"]
    assert "上一次写了：ldhtf:47" in client.prompts[1][1] and "本次只能引用以下编号：[ldhtf:39]" in client.prompts[1][1] and client.prompts[1][0] == "answer_retry"
    assert "[ldhtf:39] 《劳动合同法》第39条" in client.prompts[0][1]
    assert record["final_text"] == "可以解除[ldhtf:39]。"
    assert record["raw_citations"] == ["ldhtf:39", "ldhtf:47"] and record["final_citations"] == ["ldhtf:39"]
    # 首句在第一次生成时已推送（0.5 秒）；总时间 = 第一次失败时刻 1.0 + 重生成 0.5
    assert record["first_sentence_seconds"] == 0.5 and record["generation_seconds"] == 1.5


def test_second_failure_outputs_insufficient_basis(data):
    corpus = Corpus(data)
    client = FakeClient("依据《工资支付暂行规定》第十二条。", "仍引用[ldf:25]。")
    record = generate_answer("问题", [], ["ldhtf:39", "ldhtf:87"], corpus, client)
    assert record["regenerated"] and record["failed"] and record["refused"]
    assert record["final_text"].startswith(REFUSAL_PREFIX) and "《劳动合同法》第39条" in record["final_text"]
    assert record["first_sentence_seconds"] == record["generation_seconds"] == 1.0


def test_run_checked_stops_at_first_bad_sentence(data):
    corpus = Corpus(data)
    result = run_checked([["好[ldhtf:39]。坏[ldf:25]", 0.3], ["。后面", 0.6], ["不会到达。", 0.9]], {"ldhtf:39"}, corpus)
    assert not result["ok"] and result["pushed"] == ["好[ldhtf:39]。"] and result["end"] == 0.6


def test_refusal_gates():
    assert pre_refuse("R1", True, 0.9) and not pre_refuse("R1", False, 0.1)
    assert not pre_refuse("R2", True, 0.0)
    assert pre_refuse("R3", True, 0.4, tau=0.5) and not pre_refuse("R3", True, 0.6, tau=0.5)
    assert not pre_refuse("R3", False, 0.1, tau=0.5)
    with pytest.raises(ValueError):
        pre_refuse("R3", True, 0.1)
    assert final_refused("R2", False, 0.9, True) and not final_refused("R3", True, 0.6, False, tau=0.5)
    assert is_refusal("  现有法条依据不足以回答这个问题。") and not is_refusal("可以。现有法条依据不足以回答部分问题。")


def test_relation_summary_only_inside_evidence_with_limits(data):
    corpus = Corpus(data)
    graph = RelationGraph(corpus)
    lines = graph.summary_lines(["ldhtf:39", "ldf:25", "ldhtf:87", "ldhtf:47"])
    assert lines[:3] == [
        "《劳动合同法》第39条[ldhtf:39] ——（新法取代）→ 《劳动法》第25条[ldf:25]",
        "《劳动合同法》第87条[ldhtf:87] ——（罚则对应）→ 《劳动合同法》第39条[ldhtf:39]",
        "《劳动合同法》第87条[ldhtf:87] ——（引用）→ 《劳动合同法》第47条[ldhtf:47]",
    ]
    shared = [line for line in lines if "都涉及" in line and "[ldhtf:39] 与 《劳动法》" in line]
    # 每对最多 2 个、度数小者优先（度数相同按节点 id），Procedure 节点不算
    assert shared == ["《劳动合同法》第39条[ldhtf:39] 与 《劳动法》第25条[ldf:25] 都涉及：宽泛概念",
                      "《劳动合同法》第39条[ldhtf:39] 与 《劳动法》第25条[ldf:25] 都涉及：情形0"]
    assert all("ldhtf:10" not in line and "ldhtf:40" not in line for line in lines)
    assert len(graph.summary_lines(["ldhtf:39", "ldf:25"], max_lines=1)) == 1
    assert not any("都涉及" in l for l in graph.summary_lines(["ldhtf:39", "ldf:25"], max_degree=1))


def test_parse_grade():
    assert parse_grade({"points": [{"index": 1, "covered": True, "evidence": "句"}]}, 1) == [
        {"covered": True, "evidence": "句"}]
    assert parse_grade({"points": [{"covered": "true"}]}, 1) is None
    assert parse_grade({"points": []}, 1) is None


def test_short_numbers_map_to_evidence_ids(data):
    from src.generation.citations import bracket_numbers
    corpus = Corpus(data)
    numbering = ["ldhtf:39", "ldf:25", "ldhtf:87", "jieshi1:32", "ldf:99"]
    found = extract_citations("可以解除[1]，赔偿见[3][2]、【2,4】和[2-3]；越界[11]；旧写法[ldhtf:47]。", corpus, numbering)
    assert [(c.raw, c.article_id, c.form) for c in found] == [
        ("[1]", "ldhtf:39", "number"), ("[3]", "ldhtf:87", "number"), ("[2]", "ldf:25", "number"),
        ("[2]", "ldf:25", "number"), ("[4]", "jieshi1:32", "number"), ("[2]", "ldf:25", "number"),
        ("[3]", "ldhtf:87", "number"), ("[11]", None, "number"), ("ldhtf:47", "ldhtf:47", "bracket")]
    assert bracket_numbers("2～4") == [2, 3, 4] and bracket_numbers("5、1") == [5, 1]
    # 不是纯序号的方括号不算引用；未给 numbering 时 [n] 也不算
    assert extract_citations("见[注1]和[第2页]。", corpus, numbering) == []
    assert extract_citations("见[1]。", corpus) == []


def test_short_number_check_rules_and_mixed_forms(data):
    corpus = Corpus(data)
    numbering = ["ldhtf:39", "ldf:25", "ldf:99"]
    allowed = set(numbering)
    assert check_sentence("可以解除[1][2]。", allowed, corpus, numbering).ok
    assert not check_sentence("越界序号[4]。", allowed, corpus, numbering).ok
    assert not check_sentence("序号 0 也越界[0]。", allowed, corpus, numbering).ok
    assert not check_sentence("整条失效的证据[3]。", allowed, corpus, numbering).ok
    # 混合写法：[n] 与“《简称》第X条”同时出现，两者都要核对
    assert check_sentence("依据《劳动法》第二十五条[2]。", allowed, corpus, numbering).ok
    assert not check_sentence("依据《劳动合同法》第八十七条[1]。", allowed, corpus, numbering).ok
    assert cited_ids("甲[1]。乙《劳动法》第二十五条[2]。丙[9]。", corpus, numbering) == ["ldhtf:39", "ldf:25", "?[9]"]


def test_short_number_generation_retry_and_numbered_context(data):
    corpus = Corpus(data)
    graph = RelationGraph(corpus)
    evidence = ["ldhtf:39", "ldf:25", "ldhtf:87"]
    lines = graph.summary_lines(evidence, numbered=True)
    assert lines[0] == "[1]《劳动合同法》第39条 ——（新法取代）→ [2]《劳动法》第25条"
    client = FakeClient("可以解除[1]。|赔偿见[5]。", "可以解除[1]，赔偿见[3]。")
    record = generate_answer("问题", ["consequence"], evidence, corpus, client, relation_lines=lines)
    first_prompt, retry_prompt = client.prompts[0][1], client.prompts[1][1]
    assert "[1] 《劳动合同法》第39条" in first_prompt and "[1]～[3]" in first_prompt
    assert "ldhtf:39" not in first_prompt
    assert "上一次写了：[5]" in retry_prompt and "本次只能使用 [1]～[3]" in retry_prompt
    assert record["regenerated"] and not record["failed"]
    assert record["raw_citations"] == ["ldhtf:39", "?[5]"] and record["final_citations"] == ["ldhtf:39", "ldhtf:87"]


def test_answer_kind_rule_a_first_sentence(data):
    from src.generation.answer import answer_kind, refusal_text
    corpus = Corpus(data)
    numbering = ["ldhtf:39", "ldf:25", "ldhtf:87"]
    assert answer_kind("现有法条依据不足以回答这个问题。现有证据仅规定……[4]，但未规定……") == "refusal"
    assert answer_kind("  现有法条依据不足以回答这个问题。\n证据[1]～[3]均未规定。") == "refusal"
    assert answer_kind(refusal_text(numbering, corpus, "这个问题（生成的回答未通过引用核对）")) == "refusal"
    assert answer_kind("现有法条依据不足以回答“法院是否支持”这一核心问题，但可以明确：不予支持[1]。") == "partial"
    assert answer_kind("可以解除[1]。赔偿数额方面现有法条依据不足以回答。") == "partial"
    assert answer_kind("现有法条依据不足以回答这个问题，因为证据没有规定。") == "partial"
    assert answer_kind("可以解除[1]。") == "answer"


def test_answer_kind_no_citation_rule_kept_for_comparison(data):
    from src.generation.answer import answer_kind_no_citation as answer_kind, refusal_text
    corpus = Corpus(data)
    numbering = ["ldhtf:39", "ldf:25", "ldhtf:87"]
    assert answer_kind("现有法条依据不足以回答这个问题。证据未规定不定时工作制。", corpus, numbering) == "refusal"
    # 固定句式后附的“供参考”条文列表不算结论引用
    assert answer_kind(refusal_text(numbering, corpus), corpus, numbering) == "refusal"
    assert answer_kind("现有法条依据不足以回答这个问题。以下条文仅供参考：[1][2]。", corpus, numbering) == "refusal"
    # 有有效引用 → 部分依据不足的回答
    assert answer_kind("现有法条依据不足以回答“赔多少”这一问题，但可以解除[1]。", corpus, numbering) == "partial"
    assert answer_kind("可以解除[1]。赔偿数额方面现有法条依据不足以回答。", corpus, numbering) == "partial"
    assert answer_kind("现有法条依据不足以回答。依据《劳动法》第二十五条可以解除。", corpus, numbering) == "partial"
    # 越界或证据外的引用不算有效引用
    assert answer_kind("现有法条依据不足以回答这个问题[9]。", corpus, numbering) == "refusal"
    assert answer_kind("可以解除[1]。", corpus, numbering) == "answer"
    assert not is_refusal("可以。现有法条依据不足以回答部分问题。")


def test_cached_calls_same_key_concurrent_calls_request_once(tmp_path):
    import threading
    import time
    from concurrent.futures import ThreadPoolExecutor
    from src.kg.api import CachedCalls

    class SlowClient:
        def __init__(self):
            self.calls = 0
            self.lock = threading.Lock()

        def complete(self, payload):
            with self.lock:
                self.calls += 1
                number = self.calls
            time.sleep(0.2)  # 让其他线程在请求进行中到达
            return {"model": "fake", "usage": {}, "choices": [
                {"finish_reason": "stop", "message": {"content": json.dumps({"n": number})}}]}

    client = SlowClient()
    calls = CachedCalls(client, tmp_path)
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(lambda _: calls.call("grade", "same-key", "同一提示词"), range(6)))
    assert client.calls == 1
    assert [r["value"] for r in results] == [{"n": 1}] * 6
    assert sum(not r["hit"] for r in results) == 1 and sum(r["hit"] for r in results) == 5
    # 不同键之间不互相阻塞
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda i: calls.call("grade", f"key-{i}", f"提示词{i}"), range(3)))
    assert client.calls == 4
