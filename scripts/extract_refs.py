"""Extract explicit article references from data/articles.jsonl."""

import json
import re
from collections import Counter

if __package__:
    from .build_articles import DATA_DIR, cjk2int, read_manifest, write_jsonl
else:
    from build_articles import DATA_DIR, cjk2int, read_manifest, write_jsonl


ALIASES = {
    "劳动合同法实施条例": "ldhtf_ssl",
    "《中华人民共和国劳动合同法实施条例》": "ldhtf_ssl",
    "劳动合同法": "ldhtf",
    "《中华人民共和国劳动合同法》": "ldhtf",
    "劳动争议调解仲裁法": "ldzytjzcf",
    "调解仲裁法": "ldzytjzcf",
    "劳动法": "ldf",
    "《中华人民共和国劳动法》": "ldf",
    "社会保险法": "shbxf",
    "工伤保险条例": "gsbxtl",
    "《最高人民法院关于审理劳动争议案件适用法律问题的解释（一）》": "jieshi1",
}
SAME_LAW = ("本法", "本条例", "本解释")
BARE_EXTERNAL_LAWS = ("民事诉讼法", "公司法", "工会法")
LAW_NAMES = sorted((*ALIASES, *SAME_LAW, *BARE_EXTERNAL_LAWS), key=len, reverse=True)
LAW_PATTERN = "|".join(map(re.escape, LAW_NAMES))
NUM = r"[零一二三四五六七八九十百千]+"
ARTICLE = rf"第(?P<article>{NUM})条"
PARAGRAPH = rf"第(?P<paragraph>{NUM})款"
ITEM = rf"第(?:（{NUM}）|\({NUM}\)|{NUM})项"
LOCATOR = rf"(?:{PARAGRAPH})?(?P<item>{ITEM})?(?(item)(?:[、和]{ITEM})*)"
HEAD_RE = re.compile(
    rf"(?P<law>{LAW_PATTERN}|《[^《》\n]+》)"
    rf"(?:\s*[（(]法释〔[0-9]+〕[0-9]+号[）)])?\s*{ARTICLE}{LOCATOR}"
)
FOLLOW_RE = re.compile(rf"\s*(?P<join>[、和至])\s*{ARTICLE}{LOCATOR}")
NUMBER_RE = re.compile(NUM)


def article_targets(line, first):
    """Yield article numbers, optional locators and their literal evidence."""
    current = first
    while current is not None:
        number = cjk2int(current["article"])
        paragraph = cjk2int(current["paragraph"]) if current["paragraph"] else None
        item = cjk2int(NUMBER_RE.search(current["item"])[0]) if current["item"] else None
        start = current.start() if current is first else current.start("article") - 1
        following = FOLLOW_RE.match(line, current.end())
        if following is not None and following["join"] == "至":
            last = cjk2int(following["article"])
            evidence = line[start:following.end()]
            yield number, paragraph, item, evidence
            for interior in range(number + 1, last):
                yield interior, None, None, evidence
            if last != number:
                paragraph = cjk2int(following["paragraph"]) if following["paragraph"] else None
                item = cjk2int(NUMBER_RE.search(following["item"])[0]) if following["item"] else None
                yield last, paragraph, item, evidence
            current = FOLLOW_RE.match(line, following.end())
        else:
            yield number, paragraph, item, line[start:current.end()]
            current = following


def extract_refs(articles, article_counts):
    edges = []
    out_of_range = Counter()
    seen = set()
    for article in articles:
        src = article["id"]
        for paragraph in article["paragraphs"]:
            for line in [paragraph["text"], *paragraph["items"]]:
                for first in HEAD_RE.finditer(line):
                    law_raw = first["law"]
                    slug = article["slug"] if law_raw in SAME_LAW else ALIASES.get(law_raw)
                    for number, dst_paragraph, dst_item, evidence in article_targets(line, first):
                        key = (src, slug or law_raw.strip("《》"), number)
                        if key in seen:
                            continue
                        seen.add(key)
                        resolved = slug is not None and 1 <= number <= article_counts[slug]
                        if slug is not None and not resolved:
                            out_of_range[(slug, number)] += 1
                        edges.append({
                            "src": src,
                            "dst": f"{slug}:{number}" if resolved else None,
                            "dst_paragraph": dst_paragraph,
                            "dst_item": dst_item,
                            "src_paragraph": paragraph["no"],
                            "evidence": evidence,
                            "resolved": resolved,
                            "dst_law_raw": law_raw,
                        })
    return edges, out_of_range


def print_stats(edges, out_of_range, slugs):
    matrix = Counter()
    unresolved = Counter()
    for edge in edges:
        src_slug = edge["src"].split(":")[0]
        dst_slug = edge["dst"].split(":")[0] if edge["resolved"] else "unresolved"
        matrix[src_slug, dst_slug] += 1
        if not edge["resolved"]:
            unresolved[edge["dst_law_raw"]] += 1
    unresolved_count = sum(unresolved.values())
    print(f"总边数 {len(edges)}，resolved {len(edges) - unresolved_count}，unresolved {unresolved_count}")
    columns = [*slugs, "unresolved"]
    print("src → dst\t" + "\t".join(columns))
    for src_slug in slugs:
        print(src_slug + "\t" + "\t".join(str(matrix[src_slug, dst]) for dst in columns))
    print("unresolved 法规名及次数")
    for law, count in sorted(unresolved.items()):
        print(f"  {law}\t{count}")
    print(f"超出条号范围 {sum(out_of_range.values())}")
    for (slug, number), count in sorted(out_of_range.items()):
        print(f"  {slug}:{number}\t{count}")


if __name__ == "__main__":
    with (DATA_DIR / "articles.jsonl").open(encoding="utf-8") as source:
        articles = [json.loads(line) for line in source]
    article_counts = {entry["slug"]: entry["article_count"] for entry in read_manifest()}
    edges, out_of_range = extract_refs(articles, article_counts)
    write_jsonl(DATA_DIR / "edges_refs.jsonl", edges)
    print_stats(edges, out_of_range, list(article_counts))
