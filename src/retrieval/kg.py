from collections import defaultdict
from math import fsum, log1p

KG_RRF_MODE = "hybrid_kg_rrf"
KG_SEEDS = 5
KG_PER_SEED = 5


def kg_paths(driver, seed_ids):
    rows, _, _ = driver.execute_query(
        """
        UNWIND $seed_ids AS seed_id
        MATCH (seed:Article {id: seed_id})
        CALL (seed) {
            MATCH (seed)-[r:CITES|ELABORATES|SANCTIONS]-(neighbor:Article)
            RETURN neighbor, type(r) AS kind, null AS middle, null AS degree, elementId(r) AS path_id
            UNION ALL
            MATCH (seed)-[r:ABOUT|APPLIES_WHEN|PROVIDES|GOVERNS]->(middle)
            WITH DISTINCT seed, type(r) AS kind, middle
            MATCH (middle)<-[rel:ABOUT|APPLIES_WHEN|PROVIDES|GOVERNS]-(linked:Article)
            WHERE type(rel) = kind AND linked.status <> 'repealed'
            WITH seed, kind, middle, collect(DISTINCT linked) AS links
            UNWIND links AS neighbor
            RETURN neighbor, kind, middle.id AS middle, size(links) AS degree, elementId(middle) AS path_id
        }
        WITH seed_id, seed, neighbor, kind, middle, degree, path_id
        WHERE neighbor <> seed AND neighbor.status <> 'repealed'
        RETURN seed_id, neighbor.id AS id, kind, middle, degree, path_id
        ORDER BY seed_id, id, kind, middle, path_id
        """,
        seed_ids=seed_ids, database_="neo4j", routing_="r",
    )
    return [dict(row) for row in rows]


def rank_kg_paths(paths, seed_ids, hybrid_ids, per_seed=KG_PER_SEED):
    hybrid_rank = {article_id: rank for rank, article_id in enumerate(hybrid_ids)}
    seed_rank = {article_id: rank for rank, article_id in enumerate(seed_ids)}
    by_seed = defaultdict(lambda: defaultdict(dict))
    for path in paths:
        seed, target = path["seed_id"], path["id"]
        if seed == target or seed not in seed_rank or target not in hybrid_rank:
            continue
        by_seed[seed][target][path["kind"], path["path_id"]] = path

    best, provenance = {}, defaultdict(list)
    for seed in seed_ids:
        candidates = []
        for target, unique in by_seed[seed].items():
            values = list(unique.values())
            score = fsum(1.0 if path["degree"] is None else 1 / log1p(path["degree"]) for path in values)
            candidates.append((target, score, values))
        candidates.sort(key=lambda row: (-row[1], hybrid_rank[row[0]]))
        for target, score, values in candidates[:per_seed]:
            key = (-score, seed_rank[seed], hybrid_rank[target])
            best[target] = min(best.get(target, key), key)
            provenance[target].append({"seed_id": seed, "path_score": score, "paths": values})
    return {target: provenance[target] for target in sorted(best, key=best.__getitem__)}
