from collections import Counter, defaultdict

from scripts.revise_kg_v11 import prioritize_items
from src.kg.v11_review import (
    execute_jobs, extraction_terms, indexed_edges, keep_elaboration, list_jobs, missing_jobs, normalized_pair,
    pair_jobs,
)
from src.kg.v11_rules import deduplicate, rule_fixes, sync_sources


def article(key, text, items=(), chapter=None, status="valid"):
    return {
        "id": key, "slug": key.split(":")[0], "cite": key, "status": status, "chapter": chapter,
        "text": "\n".join([text, *items]),
        "paragraphs": [{"no": 1, "text": text, "items": list(items), "status": status}],
    }


def edge(src, kind, dst, **fields):
    return {"src": src, "type": kind, "dst": dst, **fields}


def test_list_requests_distinct_uncovered_items_and_checks_verbatim_location():
    source = article("ldf:8", "有下列情形之一的，应当办理登记：", ("劳动者受伤", "劳动者患病", "劳动者失业"))
    source["paragraphs"].append({"no": 2, "text": "无效", "items": ["甲", "乙", "丙"], "status": "repealed"})
    baseline = [
        edge("ldf:8", "APPLIES_WHEN", "Situation:劳动者受伤", paragraph=1, item=1),
        edge("ldf:8", "APPLIES_WHEN", "Situation:劳动者意外受伤", paragraph=1, item=1),
    ]
    jobs, plans = list_jobs({"ldf:8": source}, indexed_edges(baseline))
    assert len(jobs) == len(plans) == 1
    assert plans[0]["before"] == [1] and plans[0]["requested"] == [2, 3]
    term = {"paragraph": "第一款", "item": "（二）", "actors": ["劳动者"],
            "evidence": "劳动者患病", "name": "劳动者患病"}
    terms, discarded = extraction_terms(jobs[0], {"situations": [
        term, {**term, "item": 1}, {**term, "item": 3}, {**term, "item": []},
        {**term, "evidence": "劳动者患病。"},
    ]}, source)
    assert [(term["paragraph"], term["item"]) for term in terms] == [(1, 2)]
    assert Counter(row["reason"] for row in discarded) == {
        "outside_requested_location": 2, "evidence_location_mismatch": 1, "evidence_not_verbatim": 1,
    }


def test_primary_provides_list_prioritizes_one_result_per_uncovered_item():
    source = article("ldf:8", "用人单位应当履行下列义务：", ("支付工资", "缴纳社保", "安排休假"))
    one = [edge("ldf:8", "PROVIDES", f"Consequence:甲{i}", paragraph=1, item=1, evidence="支付工资")
           for i in range(3)]
    new = [edge("ldf:8", "PROVIDES", f"Consequence:乙{i}", paragraph=1, item=i, evidence=part)
           for i, part in enumerate(("缴纳社保", "安排休假"), 2)]
    _, plans = list_jobs({"ldf:8": source}, indexed_edges(one))
    assert plans[0]["bucket"] == "consequences"
    kept, added = prioritize_items(source, one, new, 3)
    assert kept == one[:1] and added == new


def test_missing_checks_only_normative_effective_text_and_only_missing_types():
    source = article("ldf:8", "劳动者患病，可以申请领取待遇。")
    disabled = article("ldf:9", "职工应当参保。", status="repealed")
    empty = article("ldf:10", "劳动关系。")
    index = indexed_edges([edge("ldf:8", "APPLIES_WHEN", "Situation:劳动者患病")])
    jobs = missing_jobs({a["id"]: a for a in (source, disabled, empty)}, index)
    assert [(job[3], job[4]) for job in jobs] == [("ldf:8", ("consequences",))]
    terms, _ = extraction_terms(jobs[0], {"situations": [{"name": "超范围"}], "consequences": []}, source)
    assert terms == []


def test_negotiation_and_catch_all_are_limited_to_the_named_edges():
    articles = {a["id"]: a for a in [
        article("ldhtf:4", "与职工代表平等协商确定。"),
        article("ldf:77", "发生劳动争议，可以协商解决。"),
        article("ldf:105", "违反本法规定，构成犯罪的，依法追究刑事责任。"),
        article("ldf:104", "工作人员挪用社会保险基金，构成犯罪的，依法追究刑事责任。"),
    ]}
    rows = [
        edge("ldhtf:4", "GOVERNS", "Procedure:协商"),
        edge("ldf:77", "GOVERNS", "Procedure:协商"),
        edge("ldhtf:4", "GOVERNS", "Procedure:调解"),
        edge("ldf:105", "SANCTIONS", "ldf:2"),
        edge("ldf:104", "SANCTIONS", "ldf:2"),
    ]
    changes = defaultdict(list)
    assert rule_fixes(rows, {}, articles, {}, changes, Counter()) == [rows[i] for i in (1, 2, 4)]
    assert len(changes[3]) == len(changes[8]) == 1


def test_specific_about_requires_existing_concept_and_retains_separate_plain_hit():
    source = article("jieshi2:14", "双方约定竞业限制，未支付经济补偿不影响条款效力，解除劳动合同应支付经济补偿。")
    only_specific = article("jieshi2:15", "双方约定竞业限制，已经支付经济补偿。")
    names = {"经济补偿": [], "竞业限制经济补偿": ["竞业限制期限内按月给予劳动者经济补偿"]}
    records = [
        edge(a["id"], "ABOUT", "Concept:经济补偿", source="rule", paragraph=1, item=None, evidence="经济补偿")
        for a in (source, only_specific)
    ]
    articles = {a["id"]: a for a in (source, only_specific)}
    counts = Counter()
    assert rule_fixes(records, {}, articles, names, defaultdict(list), counts) == [records[0]]
    assert counts["removed"] == 1
    rows = rule_fixes(records, {"Concept:竞业限制经济补偿": {}}, articles, names,
                     defaultdict(list), Counter())
    assert [(row["src"], row["dst"]) for row in rows] == [
        ("jieshi2:14", "Concept:竞业限制经济补偿"), ("jieshi2:14", "Concept:经济补偿"),
        ("jieshi2:15", "Concept:竞业限制经济补偿"),
    ]


def test_dedup_merges_provenance_and_keeps_next_step_sources():
    src, dst = "ldf:77", "Procedure:协商"
    rows = [
        edge(src, "GOVERNS", dst, evidence="调解前协商", paragraph=1, item=None),
        edge(src, "GOVERNS", dst, evidence="协商解决", paragraph=2, item=1),
        edge(dst, "NEXT_STEP", "Procedure:调解", source_articles=["ldzytjzcf:5"]),
    ]
    changes = defaultdict(list)
    merged, next_step = deduplicate(rows, changes)
    assert (merged["paragraph"], merged["item"], merged["evidence"]) == ([1, 2], [1], ["协商解决", "调解前协商"])
    assert next_step == rows[2] and len(changes[5]) == 1
    procedures = {key: {"label": "Procedure"} for key in (dst, "Procedure:调解")}
    assert sync_sources(procedures, [merged, next_step])[dst]["source_articles"] == ["ldf:77", "ldzytjzcf:5"]


def test_lower_to_upper_direction_and_principle_recheck_threshold():
    articles = {a["id"]: a for a in [
        article("shbxf:1", "国家建立保险制度。", chapter="第一章 总则"),
        article("gsbxtl:1", "用人单位给职工缴费。"),
        article("ldf:1", "保障劳动者权益。"),
    ]}
    reversed_edge = edge("shbxf:1", "ELABORATES", "gsbxtl:1", id="e")
    fixed = normalized_pair(reversed_edge, articles)
    assert (fixed["src"], fixed["dst"], fixed["source_article"]) == ("gsbxtl:1", "shbxf:1", "gsbxtl:1")
    same = edge("shbxf:1", "ELABORATES", "ldf:1", id="same")
    assert normalized_pair(same, articles) == same
    jobs = pair_jobs(articles, [reversed_edge, same])
    assert len(jobs) == 1 and "B 必须是对同一具体事项作出规定的条文" in jobs[0][2]
    assert not keep_elaboration({"relation": "ELABORATES", "confidence": 0.79, "reason": "说明"}, fixed)[0]
    assert keep_elaboration({"relation": "ELABORATES", "confidence": 0.8, "reason": "说明"}, fixed)[0]


def test_billing_failure_stops_dispatching_remaining_v11_jobs():
    class FixedResponse:
        billing_blocked = False

        def call(self, stage, key, content):
            self.billing_blocked = True
            return {"value": None, "failure": "billing_blocked"}

    jobs = [("v11_list", str(number), "") for number in range(12)]
    calls = []
    assert len(list(execute_jobs(jobs, FixedResponse(), calls))) == len(calls) == 1
