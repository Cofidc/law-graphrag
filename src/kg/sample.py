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

