import hashlib
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from src.kg.api import prompt

THRESHOLD = 0.85
# The schema's manual seeds apply to Concept; model-confirmed aliases are typed in the cache.
SEEDS = {
    "经济补偿": ["补偿金", "N", "离职补偿", "遣散费"],
    "赔偿金": ["2N", "违法解除赔偿金", "违法辞退赔偿"],
    "解除劳动合同": ["辞退", "开除", "辞职", "炒鱿鱼", "被裁"],
    "无固定期限劳动合同": ["长期合同", "无固定期限合同"],
    "二倍工资": ["双倍工资", "双倍工资差额"],
    "试用期": ["实习期", "考察期"],
    "加班费": ["加班工资", "延长工作时间工资报酬"],
    "工伤保险待遇": ["工伤赔偿", "工伤待遇"],
    "停工留薪期": ["工伤休养期", "养伤期间"],
    "劳务派遣": ["派遣", "外包派遣", "人力公司派遣"],
    "仲裁时效": ["仲裁期限", "申请仲裁的期限"],
    "医疗期": ["病假期"],
    "社会保险费": ["社保", "五险"],
    "失业保险金": ["失业金"],
    "劳动报酬": ["工资", "薪水"],
}


def normalize_seeds(terms):
    seed_names = {alias: name for name, aliases in SEEDS.items() for alias in aliases}
    normalized, merges = [], {}
    for term in terms:
        name = term["name"]
        canonical = seed_names.get(name, name) if term["label"] == "Concept" else name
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
        vectors = encoder.encode(names)
        scores = vectors @ vectors.T
        for left, right in zip(*np.where(np.triu(scores >= THRESHOLD, k=1))):
            yield label, names[left], names[right], float(scores[left, right])


def align_terms(terms, encoder, api):
    terms, merges = normalize_seeds(terms)
    pairs = sorted(similar_pairs(terms, encoder), key=lambda row: (-row[3], *row[:3]))

    def judge(pair):
        label, left, right, similarity = pair
        content = prompt("align", label=label, left=left, right=right)
        key = f"{label}:{left}--{right}"
        # Names can contain filesystem-reserved characters; key stays readable in the log.
        cache_key = hashlib.sha256(key.encode("utf-8")).hexdigest()
        return pair, key, api.call("align", cache_key, content)

    with ThreadPoolExecutor(max_workers=8) as pool:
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
        decisions.append({
            "label": label, "left": left, "right": right, "similarity": round(similarity, 6),
            "decision": decision, "reason": reason, "failure": call.get("failure"),
        })
        if decision != "yes" or call.get("failure"):
            continue
        members = groups.get((label, left), {left}) | groups.get((label, right), {right})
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
            synonyms[canonical] = sorted(set(synonyms.get(canonical, [])) | {name} | set(SEEDS.get(name, [])))
    aligned = [{
        **term, "name": canonical_name(term["label"], term["name"]),
        "aliases": sorted(set(term["aliases"]) | ({term["name"]} if (term["label"], term["name"]) in groups else set())),
    } for term in terms]
    return aligned, synonyms, merges, decisions, calls

