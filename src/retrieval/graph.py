import os
from pathlib import Path

from dotenv import load_dotenv
from neo4j import GraphDatabase

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"


def connect_graph():
    load_dotenv(ROOT / ".env")
    password = os.getenv("NEO4J_PASSWORD")
    if not password:
        raise RuntimeError("请先将 .env.example 复制为 .env 并配置 NEO4J_PASSWORD。")
    port = os.getenv("NEO4J_BOLT_PORT", "17687")
    uri = os.getenv("NEO4J_URI", f"bolt://127.0.0.1:{port}")
    return GraphDatabase.driver(uri, auth=(os.getenv("NEO4J_USER", "neo4j"), password))


def citation_neighbors(driver, seed_ids):
    rows, _, _ = driver.execute_query(
        """
        UNWIND $seed_ids AS seed_id
        MATCH (seed:Article {id: seed_id})-[ref:CITES]-(neighbor:Article)
        RETURN seed_id, neighbor.id AS id, startNode(ref).id AS src,
               endNode(ref).id AS dst, properties(ref) AS edge
        ORDER BY seed_id, id, src, dst
        """,
        seed_ids=seed_ids,
        database_="neo4j",
        routing_="r",
    )
    return [
        {
            "seed_id": row["seed_id"],
            "id": row["id"],
            "edge": {"type": "CITES", "src": row["src"], "dst": row["dst"], **row["edge"]},
        }
        for row in rows
    ]
