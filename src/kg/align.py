import hashlib
import json
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from src.kg.api import prompt

THRESHOLD = 0.85
SEED_TABLES = json.loads(Path(__file__).with_name("synonym_seeds.json").read_text(encoding="utf-8"))
SEEDS = SEED_TABLES["strict"]
QUERY_ALIASES = SEED_TABLES["query"]
SEED_NAMES = {alias: name for name, aliases in SEEDS.items() for alias in aliases}
TEMPLATE_WORDS = re.compile(r"用人单位|劳动者|用工单位|劳务派遣单位|职工|人民法院|应当|可以|依法")
BLOCKED_MERGES = {
    frozenset(("用人单位未依法缴纳工伤保险费发生工伤事故", "用人单位未参加工伤保险职工发生工伤")),
    frozenset(("职工被诊断鉴定为职业病", "职工患职业病")),
}


def strict_name(label, name, original_text=None):
    if label == "Concept" and (original_text is None or name in original_text):
        return SEED_NAMES.get(name, name)
    return name


def comparison_name(name):
    return TEMPLATE_WORDS.sub("", name).strip() or name


def normalize_seeds(terms, original_text=None):
    normalized, merges = [], {}
    for term in terms:
        name = term["name"]
        canonical = strict_name(term["label"], name, original_text)
        if canonical != name:
            merges[name] = {"label": "Concept", "from": name, "to": canonical, "method": "seed"}
        normalized.append({**term, "name": canonical})
    return normalized, list(merges.values())


def similar_pairs(terms, encoder):
    grouped = defaultdict(set)
    for term in terms:
        if term["label"] != "Procedure":
            grouped[term["label"]].add(term["name"])
    for label, unique in sorted(grouped.items()):
        names = sorted(unique)
        if len(names) < 2:
            continue
        vectors = encoder.encode([comparison_name(name) for name in names])
        scores = vectors @ vectors.T
        for left, right in zip(*np.where(np.triu(scores >= THRESHOLD, k=1))):
            yield label, names[left], names[right], float(scores[left, right])


def align_terms(terms, encoder, api, original_text=None):
    terms, merges = normalize_seeds(terms, original_text)
    pairs = sorted(similar_pairs(terms, encoder), key=lambda row: (-row[3], *row[:3]))

    def judge(pair):
        label, left, right, similarity = pair
        content = prompt("align", label=label, left=left, right=right)
        key = f"{label}:{left}--{right}"
        # Names can contain filesystem-reserved characters; key stays readable in the log.
        cache_key = hashlib.sha256(key.encode("utf-8")).hexdigest()
        return pair, key, api.call("align", cache_key, content)

    with ThreadPoolExecutor(max_workers=24) as pool:
        judged = list(pool.map(judge, pairs))

    groups, calls, decisions = {}, [], []
    for (label, left, right, similarity), key, call in judged:
        calls.append(("align", key, call))
        value = call["value"] or {}
        decision, reason = value.get("decision"), value.get("reason")
        if not call.get("failure") and (
            decision not in ("yes", "no") or not isinstance(reason, str) or not reason.strip()
        ):
            call["failure"] = "invalid_verdict"
        members = groups.get((label, left), {left}) | groups.get((label, right), {right})
        blocked = any(pair <= members for pair in BLOCKED_MERGES)
        decisions.append({
            "label": label, "left": left, "right": right, "similarity": round(similarity, 6),
            "decision": decision, "reason": reason, "failure": call.get("failure"),
            "blocked_by_review": blocked,
        })
        if decision != "yes" or call.get("failure") or blocked:
            continue
        for name in members:
            groups[label, name] = members

    def canonical_name(label, name):
        members = groups.get((label, name), {name})
        return min(members, key=lambda item: (label != "Concept" or item not in SEEDS, len(item), item))

    synonyms = {name: list(aliases) for name, aliases in SEEDS.items()}
    for label, name in sorted(groups):
        canonical = canonical_name(label, name)
        if name != canonical:
            merges.append({"label": label, "from": name, "to": canonical, "method": "bge-m3+DeepSeek"})
            # Keep the flat exchange format. Typed merges are replayed from raw decisions.
            if original_text is None or name in original_text:
                synonyms[canonical] = sorted(set(synonyms.get(canonical, [])) | {name})
    aligned = [{
        **term, "name": canonical_name(term["label"], term["name"]),
        "aliases": sorted(set(term["aliases"]) | ({term["name"]} if (term["label"], term["name"]) in groups
                      and (original_text is None or term["name"] in original_text) else set())),
    } for term in terms]
    return aligned, synonyms, merges, decisions, calls

