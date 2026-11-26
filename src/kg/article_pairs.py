from concurrent.futures import ThreadPoolExecutor
from math import isfinite

from src.kg.api import prompt
from src.kg.extraction import valid_text
from src.kg.sanctions import is_liability

CROSS_TOP_K = 5
LIABILITY_TOP_K = 8
MIN_CONFIDENCE = 0.7
PAIR_TYPES = ("SUPERSEDES", "ELABORATES", "SANCTIONS")


def candidate_pairs(articles, selected, references, vectors, sanctions=()):
    indexed = {article["id"]: article for article in articles if article["id"] in vectors}
    citations = {frozenset((ref["src"], ref["dst"])) for ref in references if ref["resolved"]}
    pairs = {}
    for source in selected:
        src = source["id"]
        if src not in indexed:
            continue
        scores = {dst: float(vector @ vectors[src]) for dst, vector in vectors.items()
                  if dst in indexed and dst != src and frozenset((src, dst)) not in citations}
        ranked = sorted(scores, key=lambda dst: (-scores[dst], dst))
        groups = {"cross": [dst for dst in ranked if indexed[dst]["slug"] != source["slug"]][:CROSS_TOP_K]}
        if is_liability(source):
            groups["liability"] = ranked[:LIABILITY_TOP_K]
        for route, candidates in groups.items():
            for rank, dst in enumerate(candidates, 1):
                pair = pairs.setdefault(frozenset((src, dst)), (source, indexed[dst], []))
                pair[2].append({"route": route, "seed": src, "rank": rank, "similarity": round(scores[dst], 6)})
    for src, dst, reason in sanctions:
        key = frozenset((src, dst))
        if src != dst and src in indexed and dst in indexed and key not in citations:
            pair = pairs.setdefault(key, (indexed[src], indexed[dst], []))
            pair[2].append({"route": "liability_model", "seed": src, "reason": reason})
    return list(pairs.values())


def validate_verdict(a, b, value):
    relation, direction, scope, reason, confidence = (
        value.get(key) for key in ("relation", "direction", "scope", "reason", "confidence")
    )
    if (relation not in (*PAIR_TYPES, "NONE") or direction not in ("A->B", "B->A")
            or not isinstance(reason, str) or not reason.strip() or type(confidence) not in (float, int)
            or not isfinite(confidence) or not 0 <= confidence <= 1):
        return None, "invalid_verdict"
    if relation == "NONE":
        return None, "model_none"
    if confidence < MIN_CONFIDENCE:
        return None, "low_confidence"
    if a["status"] == "repealed" or b["status"] == "repealed":
        return None, "repealed_endpoint"
    if relation == "ELABORATES" and a["slug"] == b["slug"]:
        return None, "elaborates_same_law"
    if relation == "SUPERSEDES" and (not isinstance(scope, str) or not scope.strip()):
        return None, "missing_scope"
    source, target = (a, b) if direction == "A->B" else (b, a)
    edge = {
        "type": relation, "src": source["id"], "dst": target["id"],
        "source_article": source["id"], "reason": reason, "confidence": confidence,
    }
    if relation == "SUPERSEDES":
        edge["scope"] = scope
    return edge, "accepted"


def judge_pairs(pairs, api, laws):
    def judge(pair):
        a, b, routes = pair
        key = f"{a['id']}--{b['id']}"
        reverse_key = f"{b['id']}--{a['id']}"
        has_cache = getattr(api, "has_cache", None)
        if has_cache and not has_cache("article_pairs", key) and has_cache("article_pairs", reverse_key):
            a, b, key = b, a, reverse_key
        content = prompt(
            "article_pairs", a_cite=a["cite"], b_cite=b["cite"],
            a_law=laws[a["slug"]]["title"], b_law=laws[b["slug"]]["title"],
            a_date=laws[a["slug"]]["effective_date"], b_date=laws[b["slug"]]["effective_date"],
            a_chapter=a.get("chapter") or "无章标题", b_chapter=b.get("chapter") or "无章标题",
            a_text=valid_text(a), b_text=valid_text(b),
        )
        call = api.call("article_pairs", key, content)
        value = call["value"]
        edge, outcome = (None, call["failure"]) if value is None else validate_verdict(a, b, value)
        verdict = {
            "a": a["id"], "b": b["id"], "candidates": routes, "outcome": outcome,
            "result": value, "edge": edge,
        }
        return verdict, ("article_pairs", key, call)

    with ThreadPoolExecutor(max_workers=24) as pool:
        results = list(pool.map(judge, pairs))
    return [result[0] for result in results], [result[1] for result in results]
