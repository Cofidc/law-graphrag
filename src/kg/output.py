import hashlib
import json
from collections import Counter, defaultdict

from src.kg.align import SEEDS
from src.kg.api import atomic_write
from src.kg.rules import node_id

NODE_LABELS = ("Law", "Article", "Concept", "Situation", "Consequence", "Procedure")
EDGE_TYPES = ("CONTAINS", "CITES", "REPEALS", "ELABORATES", "ABOUT", "APPLIES_WHEN", "PROVIDES", "GOVERNS", "NEXT_STEP")


def add_extracted(nodes, edges, terms, merges):
    nodes_by_id = {node["id"]: node for node in nodes}
    sources, aliases, definitions, attributes = defaultdict(set), defaultdict(set), defaultdict(set), defaultdict(Counter)
    for merge in merges:
        aliases[node_id(merge["label"], merge["to"])].add(merge["from"])
    for term in terms:
        label, name = term["label"], term["name"]
        target = node_id(label, name)
        nodes_by_id.setdefault(target, {"id": target, "label": label, "name": name})
        sources[target].add(term["source_article"])
        aliases[target].update(term["aliases"])
        for field in ("actor", "bearer"):
            if field in term:
                attributes[target, field][term[field]] += 1
        if term.get("role") == "define":
            definitions[target].add(term["source_article"])
        edge = {
            "type": term["type"], "src": term["source_article"], "dst": target,
            **{field: term.get(field) for field in ("source_article", "evidence", "paragraph", "item")},
        }
        for field in ("role", "polarity"):
            if field in term:
                edge[field] = term[field]
        edges.append(edge)

    conflicts = []
    for target, node in nodes_by_id.items():
        if node["label"] == "Concept":
            aliases[target].update(SEEDS.get(node["name"], []))
        node["source_articles"] = sorted(sources[target] | set(node.get("source_articles", [])))
        node["aliases"] = sorted(aliases[target] - {node["name"]})
        if definitions[target]:
            node["definition_articles"] = sorted(definitions[target])
            node["definition_article"] = node["definition_articles"][0]
        for field in ("actor", "bearer"):
            options = attributes[target, field]
            if options:
                chosen = min(options, key=lambda val: (-options[val], val))
                node[field] = chosen
                if len(options) > 1:
                    conflicts.append({"node": target, "field": field, "options": dict(options), "chosen": chosen})
    return nodes_by_id, conflicts


def identify_edges(edges):
    by_id = {}
    for edge in edges:
        payload = json.dumps(edge, ensure_ascii=False, sort_keys=True)
        key = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        by_id[key] = {"id": key, **edge}
    return list(by_id.values())


def write_jsonl(path, rows):
    atomic_write(path, "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def hub_candidates(nodes, edges):
    neighbors = defaultdict(set)
    for edge in edges:
        if edge["type"] in ("ABOUT", "APPLIES_WHEN", "PROVIDES", "GOVERNS"):
            neighbors[edge["dst"]].add(edge["src"])
    ranked = sorted(nodes, key=lambda key: (-len(neighbors[key]), key))
    return [{
        "id": key, "label": nodes[key]["label"], "name": nodes[key]["name"],
        "article_count": len(neighbors[key]), "over_threshold": len(neighbors[key]) > 25,
    } for key in ranked[:20]]


def write_review(path, selected, nodes, edges, verdicts, discarded, failures, articles):
    lines = ["# 阶段 2A 试点抽取核对", "", f"共 {len(selected)} 条法条。关联列出新建图谱节点和边。", ""]
    for article in selected:
        key = article["id"]
        lines.extend([f"## {article['cite']} · `{key}`", "", "### 原文", ""])
        lines.extend([f"> {line}" for line in article["text"].splitlines()])
        lines.extend(["", "### 节点与边", ""])
        related = [
            edge for edge in edges
            if key in {edge["src"], edge["dst"], edge["source_article"], *edge.get("source_articles", [])}
        ]
        for edge in related:
            src, dst = edge["src"], edge["dst"]
            properties = {field: value for field, value in edge.items() if field not in {"id", "src", "dst", "type", "evidence"}}
            details = json.dumps(properties, ensure_ascii=False)
            evidence = edge["evidence"].replace("\n", " ⏎ ")
            lines.append(f"- `{edge['type']}` `{src}` → `{dst}` · `{details}`")
            lines.append(f"  - 证据「{evidence}」")
            for node in (nodes[n] for n in (src, dst) if n in nodes):
                details = {k: v for k, v in node.items() if k not in ("id", "source_articles")}
                lines.append(f"  - 节点 `{json.dumps(details, ensure_ascii=False)}`")
        if not related:
            lines.append("- 无新增关联。")
        lines.extend(["", "### ELABORATES 候选判定", ""])
        matches = [row for row in verdicts if row["src"] == key or row["dst"] == key]
        if not matches:
            lines.append("- 本试点没有该条的候选判定。")
        for row in matches:
            label = "保留" if row["accepted"] else row["outcome"]
            src, dst = row["src"], row["dst"]
            lines.append(
                f"- `{src}` → `{dst}` {articles[dst]['cite']} · 第 {row['rank']} 位 · "
                f"余弦 {row['similarity']:.4f} · {row.get('decision') or '无判定'} · "
                f"置信度 {row.get('confidence')} · {label}。{row.get('reason') or ''}"
            )
        local_rejections = [row for row in discarded if row["article"] == key]
        local_failures = [row for row in failures if row["key"] == key]
        if local_rejections or local_failures:
            lines.extend(["", "### 丢弃与请求异常", ""])
            lines.extend(f"- `{json.dumps(row, ensure_ascii=False)}`" for row in local_rejections + local_failures)
        lines.append("")
    atomic_write(path, "\n".join(lines))

