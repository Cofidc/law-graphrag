import pytest

from scripts.build_articles import build_articles, read_manifest, split_law
from scripts.extract_refs import extract_refs


@pytest.fixture(scope="module")
def edges_by_src():
    counts = {entry["slug"]: entry["article_count"] for entry in read_manifest()}
    edges, _ = extract_refs(build_articles(), counts)
    grouped = {}
    for edge in edges:
        if edge["resolved"]:
            targets = grouped.setdefault(edge["src"], {})
            assert edge["dst"] not in targets
            targets[edge["dst"]] = edge
    return grouped


@pytest.mark.parametrize(("src", "targets"), [
    ("jieshi1:47", {"ldhtf:39", "ldhtf:40", "ldhtf:43"}),
    ("jieshi1:41", {"ldhtf:28", "ldhtf:46", "ldhtf:47"}),
    ("ldhtf:48", {"ldhtf:87"}),
    ("ldhtf:87", {"ldhtf:47"}),
])
def test_targets(edges_by_src, src, targets):
    assert edges_by_src[src].keys() == targets


def test_locators_and_source_paragraph(edges_by_src):
    edge = edges_by_src["ldhtf:39"]["ldhtf:26"]
    assert (edge["dst_paragraph"], edge["dst_item"]) == (1, 1)
    assert edge["src_paragraph"] == 1
    assert edge["evidence"] == "本法第二十六条第一款第一项"

    probation = edges_by_src["ldhtf:21"]
    assert {"ldhtf:39", "ldhtf:40"} <= probation.keys()
    assert probation["ldhtf:40"]["dst_item"] == 1
    assert probation["ldhtf:40"]["evidence"] == "第四十条第一项、第二项"

    assert {"ldzytjzcf:48", "ldzytjzcf:49"} <= edges_by_src["jieshi1:21"].keys()
    assert edges_by_src["jieshi2:21"]["jieshi1:32"]["dst_paragraph"] == 1


def test_implementation_regulation_references(edges_by_src):
    matches = [
        edge
        for src, targets in edges_by_src.items()
        if src.startswith("ldhtf_ssl:")
        for edge in targets.values()
        if edge["dst_law_raw"] == "劳动合同法"
    ]
    assert matches
    assert all(edge["dst"].startswith("ldhtf:") for edge in matches)
    assert edges_by_src["jieshi2:8"]["ldhtf_ssl:17"]["dst_law_raw"] == "劳动合同法实施条例"


def test_range_dedup_and_unresolved():
    entry = {"slug": "ldhtf", "title": "中华人民共和国劳动合同法"}
    source = (
        "中华人民共和国劳动合同法\n"
        "第一条 依照本法第三十六条至第三十八条、本法第三十七条第一款，"
        "以及本法第三十九条、公司法第十条、《某规定》第二条和本条第一款。"
    )
    edges, out_of_range = extract_refs(split_law(entry, source), {"ldhtf": 38})
    assert [edge["dst"] for edge in edges] == [
        "ldhtf:36", "ldhtf:37", "ldhtf:38", None, None, None,
    ]
    assert edges[1]["evidence"] == "本法第三十六条至第三十八条"
    assert edges[1]["dst_paragraph"] is None
    assert [edge["dst_law_raw"] for edge in edges[3:]] == ["本法", "公司法", "《某规定》"]
    assert all(not edge["resolved"] for edge in edges[3:])
    assert out_of_range == {("ldhtf", 39): 1}
