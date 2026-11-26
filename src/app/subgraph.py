"""证据角色、受控扩展摘要与命中子图（阶段 5 设计 5.4）。

DynamicGraph.direct 是无向存储，这里另存一份原始边（edges_refs.jsonl + kg/edges.jsonl），
画图时按原始 src → dst 定向。
"""
from collections import defaultdict

from src.retrieval.corpus import read_jsonl
from src.retrieval.dynamic import BRIDGE_FOR_INTENT, BUDGET, DEGREE_CAP
from src.retrieval.graph import DATA
from src.retrieval.intent import INTENTS
from src.retrieval.kg import KG_SEEDS

LABELS = {"CITES": "引用", "ELABORATES": "细化", "SANCTIONS": "罚则", "SUPERSEDES": "取代",
          "PROVIDES": "规定后果", "APPLIES_WHEN": "适用情形", "GOVERNS": "程序", "ABOUT": "涉及概念",
          "NEXT_STEP": "下一步"}
ARTICLE_RELATIONS = ("CITES", "ELABORATES", "SANCTIONS", "SUPERSEDES")
NODE_KINDS = ("Concept", "Situation", "Consequence", "Procedure")
TOP_K = 10  # 证据条数（混合前 10 内非种子记为 hybrid）


def load_edges(data=DATA):
    """与 DynamicGraph.load 相同的边来源。"""
    references = read_jsonl(data / "edges_refs.jsonl")
    return [{**edge, "type": "CITES"} for edge in references if edge["resolved"]] + read_jsonl(data / "kg" / "edges.jsonl")


def load_nodes(data=DATA):
    return {row["id"]: row for row in read_jsonl(data / "kg" / "nodes.jsonl")}


class SubgraphBuilder:
    def __init__(self, edges, nodes, cite, *, seeds=KG_SEEDS, degree_cap=DEGREE_CAP, budget=BUDGET):
        self.nodes = nodes
        self.cite = cite
        self.seeds = seeds
        self.degree_cap = degree_cap
        self.budget = budget
        self.between = defaultdict(set)  # 无序法条对 → {(src, dst, 关系)}
        self.strongest_direct = {}
        for edge in edges:
            kind, src, dst = edge["type"], edge["src"], edge["dst"]
            if kind in ARTICLE_RELATIONS:
                pair = frozenset((src, dst))
                self.between[pair].add((src, dst, kind))
                if kind != "SUPERSEDES":
                    score = 1.0 if kind == "CITES" else edge.get("confidence", 0.0)
                    key = (pair, kind)
                    if key not in self.strongest_direct or score > self.strongest_direct[key][0]:
                        self.strongest_direct[key] = (score, src, dst)

    # ---- 证据与受控摘要 ----
    def evidence(self, top, hybrid_ids):
        """top 为 dynamic_rrf 前 10 行；hybrid_ids 为混合检索全序。"""
        hybrid_rank = {article_id: rank for rank, article_id in enumerate(hybrid_ids, 1)}
        rows = []
        for n, row in enumerate(top, 1):
            article_id = row["id"]
            rank = hybrid_rank.get(article_id)
            if row.get("superseded_by"):
                role = "demoted"
            elif rank is not None and rank <= self.seeds:
                role = "seed"
            elif rank is not None and rank <= TOP_K:
                role = "hybrid"
            else:
                role = "expanded"
            expansions = row.get("expansions") or []
            best = expansions[0] if expansions else None
            rows.append({"n": n, "id": article_id, "cite": self.cite(article_id), "hybrid_rank": rank, "role": role,
                         "layer": best["layer"] if best else None,
                         "relation": best["paths"][0]["relation"] if best and best["paths"] else None,
                         "seed_id": best["seed_id"] if best else None,
                         "superseded_by": list(row.get("superseded_by") or [])})
        return rows

    def control(self, graph, hybrid_ids, evidence):
        """种子数、度数上限、证据预算、本题扩展候选数、因度数超限被过滤的桥接节点数、最终由扩展拉入的条数。"""
        candidates = graph.expand(hybrid_ids, INTENTS, seeds=self.seeds, per_seed=len(hybrid_ids),
                                  degree_cap=self.degree_cap, budget=None)
        kinds = set(BRIDGE_FOR_INTENT.values())
        filtered = set()
        for seed in hybrid_ids[:self.seeds]:
            for kind, node in graph.bridges.get(seed, ()):
                if kind not in kinds:
                    continue
                if len(graph.members.get((kind, node), {})) > self.degree_cap:
                    filtered.add((kind, node))
                    continue
                if kind == "GOVERNS":
                    for next_node in graph.steps.get(node, ()):
                        if len(graph.members.get((kind, next_node), {})) > self.degree_cap:
                            filtered.add((kind, next_node))
        return {"seeds": self.seeds, "degree_cap": self.degree_cap, "budget": self.budget,
                "candidates": len(candidates), "filtered_by_degree": len(filtered),
                "expanded_in": sum(1 for row in evidence if row["hybrid_rank"] is None or row["hybrid_rank"] > TOP_K)}

    # ---- 子图 ----
    def graph(self, top, evidence):
        nodes, edges = {}, {}
        for row in evidence:
            nodes[row["id"]] = {"id": row["id"], "name": row["cite"], "kind": "article", "n": row["n"],
                                "role": row["role"], "hybrid_rank": row["hybrid_rank"]}

        def article(article_id):
            if article_id not in nodes:  # 种子未进入前 10 时仍画出（不带序号）
                nodes[article_id] = {"id": article_id, "name": self.cite(article_id), "kind": "article",
                                     "role": "seed"}

        def bridge(node_id):
            if node_id not in nodes:
                info = self.nodes.get(node_id, {})
                kind = info.get("label") or node_id.split(":", 1)[0]
                nodes[node_id] = {"id": node_id, "name": info.get("name") or node_id.split(":", 1)[-1],
                                  "kind": kind if kind in NODE_KINDS else "Concept"}

        def add(src, dst, relation, style):
            key = (src, dst, relation)
            if key not in edges or style == "supersedes":
                edges[key] = {"source": src, "target": dst, "relation": relation, "label": LABELS.get(relation, relation),
                              "style": style}

        for row in top:
            records = row.get("expansions")
            if not records or not records[0]["paths"]:
                continue
            target = row["id"]
            seed = records[0]["seed_id"]
            path = records[0]["paths"][0]
            relation = path["relation"]
            article(seed)
            if path["layer"] in (1, 2):
                oriented = self.strongest_direct.get((frozenset((seed, target)), relation))
                if oriented is not None:
                    _, src, dst = oriented
                    add(src, dst, relation, "path")
            elif relation == "NEXT_STEP":
                kind, source_node, node = path["target_relation"], path["source_node"], path["node"]
                bridge(source_node)
                bridge(node)
                add(seed, source_node, kind, "path")
                add(source_node, node, "NEXT_STEP", "path")
                add(target, node, kind, "path")
            else:
                bridge(path["node"])
                add(seed, path["node"], relation, "path")
                add(target, path["node"], relation, "path")
        ids = [row["id"] for row in evidence]
        for i, first in enumerate(ids):
            for second in ids[i + 1:]:
                for src, dst, kind in sorted(self.between.get(frozenset((first, second)), ())):
                    if kind == "SUPERSEDES":
                        add(src, dst, kind, "supersedes")
                    elif (src, dst, kind) not in edges:
                        add(src, dst, kind, "direct")
        return {"nodes": list(nodes.values()), "edges": list(edges.values())}
