import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.retrieval.corpus import read_jsonl
from src.retrieval.graph import DATA, connect_graph

ARTICLE_FIELDS = (
    "id", "slug", "article_no", "cite", "chapter", "section", "text", "status", "status_note"
)
CITATION_FIELDS = ("evidence", "src_paragraph", "dst_paragraph", "dst_item")


def import_graph(driver, articles, edges):
    rows = [
        {
            "article": {field: article[field] for field in ARTICLE_FIELDS},
            "title": article["law"],
            "short": article["law_short"],
        }
        for article in articles
    ]
    article_ids = {row["article"]["id"] for row in rows}
    if len(article_ids) != len(rows):
        raise ValueError("法条 ID 重复。")
    citations = [
        {
            "src": edge["src"],
            "dst": edge["dst"],
            "properties": {field: edge[field] for field in CITATION_FIELDS},
        }
        for edge in edges if edge["resolved"]
    ]
    endpoints = {(edge["src"], edge["dst"]) for edge in citations}
    if len(endpoints) != len(citations):
        raise ValueError("已解析的引用边存在重复起止法条。")
    if any(src not in article_ids or dst not in article_ids for src, dst in endpoints):
        raise ValueError("已解析的引用边指向未收录的法条。")

    def write(tx):
        tx.run(
            """
            UNWIND $rows AS row
            MERGE (law:Law {slug: row.article.slug})
            SET law.title = row.title, law.short = row.short
            MERGE (article:Article {id: row.article.id})
            SET article += row.article
            MERGE (law)-[:CONTAINS]->(article)
            """,
            rows=rows,
        ).consume()
        tx.run(
            """
            UNWIND $edges AS edge
            MATCH (src:Article {id: edge.src}), (dst:Article {id: edge.dst})
            MERGE (src)-[ref:CITES]->(dst)
            SET ref += edge.properties
            """,
            edges=citations,
        ).consume()

    with driver.session(database="neo4j") as session:
        session.run(
            "CREATE CONSTRAINT law_slug IF NOT EXISTS FOR (law:Law) REQUIRE law.slug IS UNIQUE"
        ).consume()
        session.run(
            "CREATE CONSTRAINT article_id IF NOT EXISTS FOR (a:Article) REQUIRE a.id IS UNIQUE"
        ).consume()
        session.execute_write(write)
        return session.run(
            """
            CALL () { MATCH (n:Law) RETURN count(n) AS laws }
            CALL () { MATCH (n:Article) RETURN count(n) AS articles }
            CALL () { MATCH (:Law)-[r:CONTAINS]->(:Article) RETURN count(r) AS contains }
            CALL () { MATCH (:Article)-[r:CITES]->(:Article) RETURN count(r) AS cites }
            RETURN laws AS Law, articles AS Article, contains AS CONTAINS, cites AS CITES
            """
        ).single(strict=True).data()


def main():
    argparse.ArgumentParser(description="导入法规、法条和已解析引用到 Neo4j").parse_args()
    articles = read_jsonl(DATA / "articles.jsonl")
    edges = read_jsonl(DATA / "edges_refs.jsonl")
    with connect_graph() as driver:
        driver.verify_connectivity()
        print(json.dumps(import_graph(driver, articles, edges), ensure_ascii=False))


if __name__ == "__main__":
    main()
