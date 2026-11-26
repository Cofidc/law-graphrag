from collections import Counter

import pytest

from scripts.build_articles import DATA_DIR, build_articles, read_manifest


@pytest.fixture(scope="module")
def articles():
    return {article["id"]: article for article in build_articles()}


def test_article_counts(articles):
    expected = {entry["slug"]: entry["article_count"] for entry in read_manifest()}
    assert len(articles) == 537
    assert Counter(article["slug"] for article in articles.values()) == expected
    assert articles["ldf:107"]["article_cn"] == "第一百零七条"


def test_items_and_headings(articles):
    article = articles["ldhtf:39"]
    assert len(article["paragraphs"][0]["items"]) == 6
    assert article["chapter"] == "第四章 劳动合同的解除和终止"
    assert article["section"] is None
    assert articles["ldhtf:57"]["section"] == "第二节 劳务派遣"
    assert articles["jieshi1:1"]["chapter"] is None
    assert articles["jieshi1:1"]["section"] is None
    assert articles["gsbxtl:14"]["paragraphs"][0]["items"][0].startswith("(一)")


def test_partial_repeal(articles):
    article = articles["jieshi1:32"]
    assert article["status"] == "partially_repealed"
    assert article["status_note"] == "劳动争议解释（二）（法释〔2025〕12号）第二十一条，2025-09-01 起废止"
    assert [paragraph["status"] for paragraph in article["paragraphs"]] == ["repealed", "valid"]


def test_article_text_is_verbatim(articles):
    sources = {
        entry["slug"]: (DATA_DIR / "laws" / f"{entry['slug']}.txt").read_text(encoding="utf-8")
        for entry in read_manifest()
    }
    for article in articles.values():
        source = sources[article["slug"]]
        assert article["text"].replace("\n", "") in source.replace("\n", ""), article["id"]
        assert "\n" + article["text"] + "\n" in source + "\n", article["id"]
