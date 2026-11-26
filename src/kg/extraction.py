import json
import re

from src.kg.api import prompt
from src.kg.align import normalize_seeds
from src.kg.rules import PROCEDURES

SPECS = {
    "concepts": ("Concept", "ABOUT", 3, "role", {"define", "main"}),
    "situations": ("Situation", "APPLIES_WHEN", 6, "actor", {"用人单位", "劳动者", "其他"}),
    "consequences": ("Consequence", "PROVIDES", 4, "bearer", {"用人单位", "劳动者", "工伤保险基金", "其他"}),
    "procedures": ("Procedure", "GOVERNS", None, None, None),
}
GENERIC_NAMES = {"用人单位", "劳动者", "职工", "劳动合同", "劳动关系", "权利", "义务"}


def valid_text(article):
    return "\n".join(
        f"【第{p['no']}款】\n" + "\n".join([p["text"], *p["items"]])
        for p in article["paragraphs"] if p["status"] == "valid"
    )


def evidence_error(article, term):
    evidence = term.get("evidence")
    if not isinstance(evidence, str) or not evidence.strip() or evidence not in article["text"]:
        return "evidence_not_verbatim"
    number = term.get("paragraph")
    paragraph = next((p for p in article["paragraphs"] if p["no"] == number), None)
    if type(number) is not int or paragraph is None:
        return "invalid_paragraph"
    if paragraph["status"] != "valid" or article["status"] == "repealed":
        return "repealed_paragraph"
    item = term.get("item")
    if item is None:
        location = "\n".join([paragraph["text"], *paragraph["items"]])
    elif type(item) is int and 1 <= item <= len(paragraph["items"]):
        location = paragraph["items"][item - 1]
    else:
        return "invalid_item"
    return None if evidence in location else "evidence_location_mismatch"


def term_error(article, bucket, term):
    if not isinstance(term, dict):
        return "invalid_term"
    name = term.get("name")
    label, _, _, field, options = SPECS[bucket]
    if not isinstance(name, str) or not name or name != name.strip():
        return "invalid_name"
    if label == "Procedure" and name not in PROCEDURES:
        return "unknown_procedure"
    if label != "Procedure":
        max_chars = 10 if label == "Concept" else 20
        if name in GENERIC_NAMES or re.fullmatch(r"[\d〇零一二三四五六七八九十百千万亿年月日时天个%，.%至到半]+", name):
            return "generic_or_numeric_name"
        if not 2 <= len(name) <= max_chars or name.endswith(("的", "等")):
            return "invalid_name"
    aliases = term.get("aliases")
    if (not isinstance(aliases, list) or len(aliases) > 3
            or any(not isinstance(alias, str) or not alias.strip() for alias in aliases)):
        return "invalid_aliases"
    if field and term.get(field) not in tuple(options):
        return f"invalid_{field}"
    if label == "Consequence" and term.get("polarity") not in ("positive", "negative"):
        return "invalid_polarity"
    return evidence_error(article, term)


def validate_extraction(article, value):
    accepted, discarded = [], []
    for bucket, (label, edge, limit, field, _) in SPECS.items():
        terms = value.get(bucket)
        if not isinstance(terms, list):
            discarded.append({"article": article["id"], "bucket": bucket, "reason": "invalid_bucket"})
            continue
        seen = set()
        for index, term in enumerate(terms):
            reason = "article_limit" if limit is not None and index >= limit else term_error(article, bucket, term)
            if reason is None:
                fields = ["name", "paragraph", "item", "aliases", "evidence"]
                if field:
                    fields.append(field)
                if label == "Consequence":
                    fields.append("polarity")
                clean = {field: term.get(field) for field in fields}
                key = tuple(clean.get(field) for field in ("name", "paragraph", "item", "role", "polarity"))
                if key in seen:
                    reason = "duplicate_extraction"
                seen.add(key)
            if reason:
                discarded.append({"article": article["id"], "bucket": bucket, "reason": reason, "term": term})
                continue
            accepted.append({**clean, "label": label, "type": edge, "source_article": article["id"]})
    return accepted, discarded


def extract_articles(articles, api):
    terms, discarded, calls = [], [], []
    names = {spec[0]: set() for spec in SPECS.values() if spec[0] != "Procedure"}
    for article in articles:
        content = prompt(
            "extract", cite=article["cite"], text=valid_text(article),
            procedures="、".join(PROCEDURES),
            existing_names=json.dumps({kind: sorted(values) for kind, values in names.items()}, ensure_ascii=False),
        )
        call = api.call("extract", article["id"], content)
        calls.append(("extract", article["id"], call))
        if call["value"] is None:
            continue
        accepted, rejected = validate_extraction(article, call["value"])
        terms.extend(accepted)
        discarded.extend(rejected)
        normalized, _ = normalize_seeds(accepted)
        for term in normalized:
            if term["label"] in names:
                names[term["label"]].add(term["name"])
    return terms, discarded, calls

