from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from src.kg.api import prompt
from src.kg.extraction import valid_text


def is_liability(article):
    return "法律责任" in (article["chapter"] or "")


def parse_candidates(value, source, eligible):
    rows = value.get("candidates")
    if not isinstance(rows, list):
        return [], {"invalid_candidate_list": 1}
    accepted, seen, dropped = [], set(), Counter()
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            dropped["invalid_candidate"] += 1
            continue
        target, reason = row["id"], row.get("reason")
        if target == source or target not in eligible:
            dropped["ineligible_id"] += 1
        elif target in seen:
            dropped["duplicate_id"] += 1
        elif not isinstance(reason, str) or not reason.strip():
            dropped["missing_reason"] += 1
        else:
            accepted.append((target, reason))
            seen.add(target)
    return accepted, dict(dropped)


def discover_sanctions(articles, selected, api):
    by_law = {}
    for source in selected:
        if not is_liability(source) or source["slug"] in by_law:
            continue
        allowed = {source["slug"], "ldhtf"} if source["slug"] == "ldhtf_ssl" else {source["slug"]}
        candidates = [article for article in articles if article["slug"] in allowed and article["status"] != "repealed"]
        by_law[source["slug"]] = (
            {article["id"] for article in candidates},
            "\n\n".join(f"[{a['id']}] {a['cite']}\n{valid_text(a)}" for a in candidates),
        )

    def discover(source):
        eligible, corpus = by_law[source["slug"]]
        key = source["id"]
        call = api.call("sanctions_candidates", key, prompt(
            "sanctions_candidates", cite=source["cite"], article_id=key, text=valid_text(source), corpus=corpus,
        ))
        if call["value"] is None:
            return [], {}, ("sanctions_candidates", key, call)
        proposals, dropped = parse_candidates(call["value"], key, eligible)
        if "invalid_candidate_list" in dropped:
            call["failure"] = "invalid_candidate_list"
        return [(key, dst, reason) for dst, reason in proposals], dropped, ("sanctions_candidates", key, call)

    with ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(discover, (article for article in selected if is_liability(article))))
    return [proposal for proposals, _, _ in results for proposal in proposals], {
        record[1]: dropped for _, dropped, record in results if dropped
    }, [record for _, _, record in results]


def candidate_stats(verdicts):
    stats = Counter({
        "vector_candidates": 0, "model_candidates": 0, "overlap_candidates": 0, "new_candidates": 0,
        "vector_confirmed_sanctions": 0, "model_confirmed_sanctions": 0, "new_confirmed_sanctions": 0,
    })
    for row in verdicts:
        routes = row["candidates"]
        vector = any(route["route"] != "liability_model" for route in routes)
        model = any(route["route"] == "liability_model" for route in routes)
        stats["vector_candidates"] += int(vector)
        stats["model_candidates"] += int(model)
        stats["overlap_candidates"] += int(vector and model)
        stats["new_candidates"] += int(model and not vector)
        if row["edge"] and row["edge"]["type"] == "SANCTIONS":
            stats["vector_confirmed_sanctions"] += int(vector)
            stats["model_confirmed_sanctions"] += int(model)
            stats["new_confirmed_sanctions"] += int(model and not vector)
    return dict(stats)
