from collections import defaultdict
from random import Random

PILOT_SEED = 42
PILOT_PER_LAW = 5


def select_pilot(articles):
    grouped = defaultdict(list)
    for article in articles:
        if article["status"] != "repealed":
            grouped[article["slug"]].append(article)
    if len(grouped) != 8:
        raise ValueError(f"试点要求 8 部法规，实际 {len(grouped)} 部。")
    rng = Random(PILOT_SEED)
    return [
        article for slug in sorted(grouped)
        for article in sorted(
            rng.sample(sorted(grouped[slug], key=lambda row: row["article_no"]), PILOT_PER_LAW),
            key=lambda row: row["article_no"],
        )
    ]


def ordered_articles(articles, manifest):
    slugs = {law["slug"]: position for position, law in enumerate(manifest)}
    return sorted(articles, key=lambda row: (slugs[row["slug"]], row["article_no"]))


def pilot_scope(articles, manifest, sample_ids, questions):
    gold = defaultdict(list)
    for question in questions:
        for article in dict.fromkeys(question["gold_articles"]):
            gold[article].append(question["qid"])
    by_id = {row["id"]: row for row in articles if row["status"] != "repealed"}
    selected = ordered_articles([by_id[key] for key in set(sample_ids) | gold.keys()], manifest)
    return selected, {
        "original_pilot_ids": sample_ids,
        "test_gold_articles": dict(sorted(gold.items())),
        "test_only_ids": [row["id"] for row in selected if row["id"] not in sample_ids],
        "selected_ids": [row["id"] for row in selected],
    }
