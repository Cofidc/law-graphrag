import json
import re
import unicodedata

from src.kg.align import normalize_seeds, strict_name
from src.kg.api import prompt
from src.kg.rules import PROCEDURES, PROCEDURE_ALIASES

PARTIES = (
    "用人单位", "劳动者", "用工单位", "劳务派遣单位", "发包或被挂靠单位", "工伤保险基金",
    "失业保险基金", "其他社会保险基金", "劳动行政部门", "社会保险经办机构", "社会保险费征收机构",
    "仲裁机构", "人民法院", "其他",
)
SPECS = {
    "concepts": ("Concept", "ABOUT", 3, "role"),
    "situations": ("Situation", "APPLIES_WHEN", 6, "actors"),
    "consequences": ("Consequence", "PROVIDES", 4, "bearers"),
    "procedures": ("Procedure", "GOVERNS", None, None),
}
GENERIC_NAMES = {
    "用人单位", "劳动者", "职工", "用工单位", "劳务派遣单位", "劳动合同", "劳动关系", "解除劳动合同",
    "劳动报酬", "工资", "社会保险", "工伤", "权利", "义务",
}
INSTITUTIONS = re.compile(r"(?:委员会|人民法院|仲裁机构|行政部门|经办机构|征收机构|工会|人民政府|保险基金)$")
PROCEDURE_NAMES = set(PROCEDURES) | {alias for aliases in PROCEDURE_ALIASES.values() for alias in aliases}
NEGATIVE = re.compile(r"不得|不予|不[应可准许能再]|不认定|不视为|不构成|无需|无须|无权|禁止|毋须|不用")
VAGUE = re.compile(r"(?:依法|依规|应当|可以|应予|予以|及时|妥善|相关|相应|有关)|[\s，。；、]")
VAGUE_ACTIONS = {"处理", "作出处理", "承担责任", "承担法律责任", "追究法律责任", "负责", "处置", "支持", "赔偿", "承担赔偿责任", "支付待遇", "支付费用"}


def valid_text(article):
    return "\n".join(
        f"【第{p['no']}款】\n" + "\n".join([p["text"], *p["items"]])
        for p in article["paragraphs"] if p["status"] == "valid"
    )


def limits(article):
    listed = sum(len(p["items"]) for p in article["paragraphs"] if p["status"] == "valid")
    return {"concepts": 3, "situations": max(6, listed), "consequences": max(4, listed), "procedures": None}


def normalize_number(value, field):
    if not isinstance(value, str):
        return value
    value_nfkc = unicodedata.normalize("NFKC", value).strip()
    suffix = "款" if field == "paragraph" else "项"
    match = re.fullmatch(rf"(?:(?:第\s*)?([0-9]+|[零一二两三四五六七八九十]+)\s*{suffix}?|\(([0-9]+|[零一二两三四五六七八九十]+)\))", value_nfkc)
    if not match:
        return value
    raw = match[1] or match[2]
    if raw.isdigit():
        return int(raw)
    digits = {**dict(zip("零一二三四五六七八九", range(10))), "两": 2}
    if raw in digits:
        return digits[raw]
    if len(raw) <= 3 and raw.count("十") == 1:
        tens, ones = raw.split("十")
        if (not tens or tens in digits) and (not ones or ones in digits):
            return (digits[tens] if tens else 1) * 10 + digits.get(ones, 0)
    return value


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
        location = "\n".join([paragraph["text"], *paragraph["items"]])
        # A verbatim span can include a list heading, but must touch the claimed item.
        if evidence not in paragraph["items"][item - 1]:
            start = len(paragraph["text"]) + 1 + sum(len(line) + 1 for line in paragraph["items"][:item - 1])
            stop = start + len(paragraph["items"][item - 1])
            if not any(m.start() < stop and m.end() > start for m in re.finditer(re.escape(evidence), location)):
                return "evidence_location_mismatch"
    else:
        return "invalid_item"
    return None if evidence in location else "evidence_location_mismatch"


def term_error(article, bucket, term):
    label, _, _, field = SPECS[bucket]
    name = term.get("name")
    if not isinstance(name, str) or not name or name != name.strip():
        return "invalid_name"
    if label == "Procedure" and name not in PROCEDURES:
        return "unknown_procedure"
    if label != "Procedure":
        name = strict_name(label, name, article["text"])
        max_chars = {"Concept": 12, "Situation": 24, "Consequence": 20}[label]
        if name in GENERIC_NAMES or re.fullmatch(r"[\d〇零一二三四五六七八九十百千万亿年月日时天个%，.%至到半]+", name):
            return "generic_or_numeric_name"
        if label == "Concept" and (name in PROCEDURE_NAMES or INSTITUTIONS.search(name)):
            return "procedure_or_institution_concept"
        if label == "Consequence":
            if NEGATIVE.search(name):
                return "negative_consequence_name"
            action = VAGUE.sub("", name)
            for party in PARTIES:
                action = action.removeprefix(party)
            if action in VAGUE_ACTIONS:
                return "vague_consequence_name"
        if not 2 <= len(name) <= max_chars or name.endswith(("的", "等")):
            return "invalid_name"
    aliases = term.get("aliases", [])
    if not isinstance(aliases, list) or any(not isinstance(alias, str) or not alias.strip() for alias in aliases):
        return "invalid_aliases"
    if field == "role" and term.get(field) not in ("define", "main"):
        return "invalid_role"
    if field in ("actors", "bearers"):
        parties = term.get(field)
        if not isinstance(parties, list) or not parties or any(party not in PARTIES for party in parties):
            return f"invalid_{field}"
    if label == "Consequence" and term.get("polarity") not in ("positive", "negative"):
        return "invalid_polarity"
    return evidence_error(article, term)


def validate_extraction(article, value, normalizations=None):
    accepted, discarded = [], []
    bounds = limits(article)
    original = valid_text(article)
    for bucket, (label, edge, _, field) in SPECS.items():
        terms = value.get(bucket)
        if not isinstance(terms, list):
            discarded.append({"article": article["id"], "bucket": bucket, "reason": "invalid_bucket"})
            continue
        seen = set()
        for index, term in enumerate(terms):
            if bounds[bucket] is not None and index >= bounds[bucket]:
                reason = "article_limit"
            elif not isinstance(term, dict):
                reason = "invalid_term"
            else:
                fields = ["name", "paragraph", "item", "aliases", "evidence"]
                if field:
                    fields.append(field)
                if label == "Consequence":
                    fields.append("polarity")
                clean = {key: term.get(key) for key in fields}
                clean["aliases"] = term.get("aliases", [])
                for locator in ("paragraph", "item"):
                    old = clean[locator]
                    new = normalize_number(old, locator)
                    if new != old and normalizations is not None:
                        normalizations.append({"article": article["id"], "bucket": bucket, "field": locator,
                                               "before": old, "after": new, "name": clean["name"]})
                    clean[locator] = new
                reason = term_error(article, bucket, clean)
                if reason is None:
                    key = tuple(clean.get(k) for k in ("name", "paragraph", "item", "role", "polarity"))
                    if key in seen:
                        reason = "duplicate_extraction"
                    seen.add(key)
            if reason:
                discarded.append({"article": article["id"], "bucket": bucket, "reason": reason, "term": term})
                continue
            verified_aliases = [alias for alias in clean["aliases"] if alias in original]
            for alias in sorted(set(clean["aliases"]) - set(verified_aliases)):
                discarded.append({"article": article["id"], "bucket": bucket, "reason": "alias_not_verbatim",
                                  "term": {"name": clean["name"], "alias": alias}})
            clean["aliases"] = verified_aliases
            accepted.append({**clean, "label": label, "type": edge, "source_article": article["id"]})
    return accepted, discarded


class ExistingNames:
    def __init__(self, vectors, encoder, original_text=None):
        self.vectors = vectors
        self.encoder = encoder
        self.original_text = original_text
        self.names = {label: set() for label, _, _, _ in SPECS.values() if label != "Procedure"}
        self.name_vectors = {}

    def nearest(self, article_id):
        query = self.vectors.get(article_id)
        return {
            label: sorted(names, key=lambda name: (-float(self.name_vectors[name] @ query), name))[:15]
            if names and query is not None else [] for label, names in self.names.items()
        }

    def update(self, terms):
        normalized, _ = normalize_seeds(terms, self.original_text)
        for term in normalized:
            if term["label"] in self.names:
                self.names[term["label"]].add(term["name"])
        new = sorted(set().union(*self.names.values()) - self.name_vectors.keys())
        if new and self.encoder is not None:
            self.name_vectors.update(zip(new, self.encoder.encode(new)))


def extract_articles(articles, api, names=None, normalizations=None, *, replay_names=None, replay_ids=(), progress=False):
    terms, discarded, calls = [], [], []
    for index, article in enumerate(articles, 1):
        prior_names = replay_names if article["id"] in replay_ids else names
        bounds = limits(article)
        content = prompt(
            "extract", cite=article["cite"], text=valid_text(article),
            procedures="；".join(f"{name}（{'、'.join(aliases)}）" if aliases else name
                                for name, aliases in PROCEDURE_ALIASES.items()),
            existing_names=json.dumps(prior_names.nearest(article["id"]) if prior_names else {}, ensure_ascii=False),
            max_situations=bounds["situations"], max_consequences=bounds["consequences"],
            banned_concepts="、".join(sorted(GENERIC_NAMES)), parties="、".join(PARTIES),
        )
        call = api.call("extract", article["id"], content)
        calls.append(("extract", article["id"], call))
        if progress and (index % 25 == 0 or index == len(articles)):
            print(f"逐条抽取 {index}/{len(articles)}，缓存命中 {sum(row.get('hit', False) for _, _, row in calls)}。", flush=True)
        if call["value"] is None:
            continue
        accepted, rejected = validate_extraction(article, call["value"], normalizations)
        terms.extend(accepted)
        discarded.extend(rejected)
        if names:
            names.update(accepted)
        if replay_names and prior_names is replay_names:
            replay_names.update(accepted)
    return terms, discarded, calls
