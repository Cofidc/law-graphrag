"""Split the law corpus into the article format in docs/数据格式.md."""

import json
import re
from pathlib import Path

if __package__:
    from .check_laws import ARTICLE_RE, cjk2int
else:
    from check_laws import ARTICLE_RE, cjk2int


DATA_DIR = Path(__file__).resolve().parents[1] / "data"
LAW_SHORT = {
    "ldhtf": "劳动合同法",
    "ldf": "劳动法",
    "ldhtf_ssl": "劳动合同法实施条例",
    "ldzytjzcf": "劳动争议调解仲裁法",
    "jieshi1": "劳动争议解释（一）",
    "jieshi2": "劳动争议解释（二）",
    "shbxf": "社会保险法",
    "gsbxtl": "工伤保险条例",
}
REPEALED_PARAGRAPHS = {
    "jieshi1:32": (
        {1},
        "劳动争议解释（二）（法释〔2025〕12号）第二十一条，2025-09-01 起废止",
    ),
}
HEADING_RE = re.compile(r"^第[一二三四五六七八九十百千零]+([编章节])\s+\S")
ITEM_RE = re.compile(r"^(?:（[一二三四五六七八九十百零]+）|\([一二三四五六七八九十百零]+\))")


def read_manifest(data_dir=DATA_DIR):
    return json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))


def write_jsonl(path, records):
    with path.open("w", encoding="utf-8", newline="\n") as output:
        for record in records:
            output.write(json.dumps(record, ensure_ascii=False) + "\n")


def split_law(entry, source):
    slug = entry["slug"]
    law_short = LAW_SHORT[slug]
    chapter = section = None
    article = None
    raw_lines = []

    for line in source.splitlines()[1:]:
        if not line.strip():
            continue
        heading = HEADING_RE.match(line)
        start = ARTICLE_RE.match(line)
        if heading or start:
            if article is not None:
                article["text"] = "\n".join(raw_lines)
                yield article
                article = None

        if heading:
            if heading[1] == "节":
                section = line
            else:
                chapter, section = line, None
            continue

        if start:
            number = cjk2int(start[1])
            article_id = f"{slug}:{number}"
            repealed, note = REPEALED_PARAGRAPHS.get(article_id, (set(), None))
            article = {
                "id": article_id,
                "slug": slug,
                "law": entry["title"],
                "law_short": law_short,
                "article_no": number,
                "article_cn": start[0],
                "cite": f"《{law_short}》{start[0]}",
                "chapter": chapter,
                "section": section,
                "paragraphs": [],
                "text": "",
                "status": "partially_repealed" if repealed else "valid",
                "status_note": note,
            }
            raw_lines = [line]
            line = line[start.end():].removeprefix(" ")
        elif article is None:
            continue
        else:
            raw_lines.append(line)

        paragraphs = article["paragraphs"]
        if ITEM_RE.match(line):
            paragraphs[-1]["items"].append(line)
        else:
            number = len(paragraphs) + 1
            paragraphs.append({
                "no": number,
                "text": line,
                "items": [],
                "status": "repealed" if number in repealed else "valid",
            })

    if article is not None:
        article["text"] = "\n".join(raw_lines)
        yield article


def build_articles(data_dir=DATA_DIR):
    articles = []
    for entry in read_manifest(data_dir):
        slug = entry["slug"]
        source = (data_dir / "laws" / f"{slug}.txt").read_text(encoding="utf-8")
        law_articles = list(split_law(entry, source))
        expected = list(range(1, entry["article_count"] + 1))
        if [article["article_no"] for article in law_articles] != expected:
            raise ValueError(f"{slug} 的条号与 manifest 不一致")
        articles.extend(law_articles)
    return articles


if __name__ == "__main__":
    articles = build_articles()
    write_jsonl(DATA_DIR / "articles.jsonl", articles)
    print(f"法条总数 {len(articles)}")
