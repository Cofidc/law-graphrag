import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.kg.output import EDGE_TYPES, NODE_LABELS
from src.retrieval.corpus import read_jsonl
from src.retrieval.graph import DATA, connect_graph

RELATION_ENDPOINTS = {
    "ABOUT": ("Article", "Concept"),
    "APPLIES_WHEN": ("Article", "Situation"),
    "PROVIDES": ("Article", "Consequence"),
    "GOVERNS": ("Article", "Procedure"),
    "REPEALS": ("Article", "Article"),
    "ELABORATES": ("Article", "Article"),
    "SUPERSEDES": ("Article", "Article"),
    "SANCTIONS": ("Article", "Article"),
    "NEXT_STEP": ("Procedure", "Procedure"),
}
NEW_LABELS = NODE_LABELS[2:]


def grouped_rows(rows, field, allowed):
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        if row[field] not in allowed or row["id"] in seen:
            raise ValueError(f"无效或重复的图谱记录：{row['id']}")
        groups[row[field]].append(row)
        seen.add(row["id"])
    return groups


def import_kg(driver, nodes, edges, previous_nodes=(), previous_edges=()):
    node_groups = grouped_rows(nodes, "label", NEW_LABELS)
    edge_groups = grouped_rows(edges, "type", RELATION_ENDPOINTS)
    retired_node_ids = {row["id"] for row in previous_nodes if row["label"] in NEW_LABELS} - {
        row["id"] for row in nodes
    }
    retired_edge_ids = {row["id"] for row in previous_edges if row["type"] in RELATION_ENDPOINTS} - {
        row["id"] for row in edges
    }

    def write(tx):
        if retired_edge_ids:
            tx.run("""
                MATCH ()-[r]->()
                WHERE type(r) IN $types AND r.id IN $ids
                DELETE r
                """, types=list(RELATION_ENDPOINTS), ids=sorted(retired_edge_ids)).consume()
        if retired_node_ids:
            tx.run("""
                MATCH (n)
                WHERE any(label IN labels(n) WHERE label IN $labels)
                  AND n.id IN $ids AND NOT EXISTS { MATCH (n)--() }
                DELETE n
                """, labels=list(NEW_LABELS), ids=sorted(retired_node_ids)).consume()
        for label, group in node_groups.items():
            rows = [{k: v for k, v in row.items() if k != "label"} for row in group]
            tx.run(f"""
                UNWIND $rows AS row
                MERGE (n:{label} {{name: row.name}})
                SET n = row
                """, rows=rows).consume()
        for kind, group in edge_groups.items():
            source_label, target_label = RELATION_ENDPOINTS[kind]
            rows = [{
                "src": row["src"], "dst": row["dst"],
                "props": {k: v for k, v in row.items() if k not in {"src", "dst", "type"}},
            } for row in group]
            count = tx.run(f"""
                UNWIND $rows AS row
                MATCH (src:{source_label} {{id: row.src}}), (dst:{target_label} {{id: row.dst}})
                MERGE (src)-[r:{kind} {{id: row.props.id}}]->(dst)
                SET r = row.props
                RETURN count(r) AS total
                """, rows=rows).single(strict=True)["total"]
            if count != len(group):
                raise ValueError(f"{kind} 有 {len(group) - count} 条边的端点缺失。请先运行 scripts/import_neo4j.py。")

    with driver.session(database="neo4j") as session:
        for label in NEW_LABELS:
            session.run(f"""
                CREATE CONSTRAINT kg_{label.lower()}_name IF NOT EXISTS
                FOR (n:{label}) REQUIRE n.name IS UNIQUE
                """).consume()
        session.execute_write(write)
        nodes_count = dict.fromkeys(NODE_LABELS, 0)
        for row in session.run("MATCH (n) UNWIND labels(n) AS label RETURN label, count(*) AS total"):
            nodes_count[row["label"]] = row["total"]
        edges_count = dict.fromkeys(EDGE_TYPES, 0)
        for row in session.run("MATCH ()-[r]->() RETURN type(r) AS relation, count(*) AS total"):
            edges_count[row["relation"]] = row["total"]
        return {"nodes": nodes_count, "edges": edges_count}


def main():
    parser = argparse.ArgumentParser(description="将新增知识图谱节点和关系导入 Neo4j")
    parser.add_argument("--previous", type=Path, help="提供上一版的节点和边快照，移除仅在该快照中存在的图谱记录")
    args = parser.parse_args()
    kg_dir = DATA / "kg"
    log = json.loads((kg_dir / "build_log.json").read_text(encoding="utf-8"))
    if log["status"] != "complete":
        raise SystemExit("图谱构建未完成，请查看 build_log.json。")
    with connect_graph() as driver:
        driver.verify_connectivity()
        previous_nodes = read_jsonl(args.previous / "nodes.jsonl") if args.previous else []
        previous_edges = read_jsonl(args.previous / "edges.jsonl") if args.previous else []
        result = import_kg(driver, read_jsonl(kg_dir / "nodes.jsonl"), read_jsonl(kg_dir / "edges.jsonl"),
                           previous_nodes, previous_edges)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()

