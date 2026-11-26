import hashlib
import json
from collections import Counter, defaultdict
from random import Random

from src.kg.align import SEEDS
from src.kg.api import atomic_write
from src.kg.article_pairs import PAIR_TYPES
from src.kg.connectivity import BRIDGE_LINKS, connectivity_markdown
from src.kg.rules import node_id

NODE_LABELS = ("Law", "Article", "Concept", "Situation", "Consequence", "Procedure")
EDGE_TYPES = ("CONTAINS", "CITES", "REPEALS", *PAIR_TYPES, "ABOUT", "APPLIES_WHEN", "PROVIDES", "GOVERNS", "NEXT_STEP")


def add_extracted(nodes, edges, terms):
    nodes_by_id = {node["id"]: node for node in nodes}
    sources, aliases, attributes = defaultdict(set), defaultdict(set), defaultdict(Counter)
    for term in terms:
        label, name = term["label"], term["name"]
        target = node_id(label, name)
        nodes_by_id.setdefault(target, {"id": target, "label": label, "name": name})
        sources[target].add(term["source_article"])
        aliases[target].update(term["aliases"])
        edge = {
            "type": term["type"], "src": term["source_article"], "dst": target,
            **{field: term.get(field) for field in ("source_article", "evidence", "paragraph", "item")},
        }
        for field in ("actors", "bearers"):
            if field in term:
                parties = tuple(sorted(set(term[field])))
                attributes[target, field][parties] += 1
                edge[field] = list(parties)
        for field in ("role", "polarity"):
            if field in term:
                edge[field] = term[field]
        edges.append(edge)

    conflicts = []
    for target, node in nodes_by_id.items():
        if node["label"] == "Concept":
            aliases[target].update(SEEDS.get(node["name"], []))
        node["source_articles"] = sorted(sources[target] | set(node.get("source_articles", [])))
        node["aliases"] = sorted((aliases[target] | set(node.get("aliases", []))) - {node["name"]})
        for field in ("actors", "bearers"):
            options = attributes[target, field]
            if options:
                chosen = min(options, key=lambda val: (-options[val], val))
                node[field] = list(chosen)
                if len(options) > 1:
                    conflicts.append({
                        "node": target, "field": field, "chosen": list(chosen),
                        "options": [{"values": list(values), "count": count} for values, count in sorted(options.items())],
                    })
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


def degree_stats(nodes, edges):
    neighbors = defaultdict(set)
    for edge in edges:
        if edge["type"] in BRIDGE_LINKS:
            neighbors[edge["dst"]].add(edge["src"])
    ranked = sorted(nodes, key=lambda key: (-len(neighbors[key]), key))
    distribution = Counter(len(neighbors[key]) for key in ranked)
    bridge_count = sum(count for degree, count in distribution.items() if degree >= 2)
    return {
        "distribution": dict(sorted(distribution.items())),
        "middle_nodes": len(nodes), "bridge_nodes": bridge_count,
        "bridge_rate": bridge_count / len(nodes) if nodes else 0.0,
        "hub_candidates": [{
            "id": key, "label": nodes[key]["label"], "name": nodes[key]["name"],
            "article_count": len(neighbors[key]),
        } for key in ranked[:20]],
    }


def verdict_line(row):
    raw = row["result"] or {}
    routes = "、".join(
        (f"{r['seed']} 模型候选：{r['reason']}" if r["route"] == "liability_model"
         else f"{r['seed']} {r['route']} 第 {r['rank']} 位（{r['similarity']:.4f}）")
        for r in row["candidates"]
    )
    return (
        f"- A `{row['a']}` · B `{row['b']}` · {routes} · "
        f"`{raw.get('relation', '—')}` `{raw.get('direction', '—')}` · "
        f"置信度 {raw.get('confidence', '—')} · `{row['outcome']}`。"
        f"{raw.get('reason', '')}" + (f" 范围：{raw['scope']}" if raw.get("scope") else "")
    )


def stratified_pair_sample(verdicts, size=30, seed=42):
    groups = {kind: [row for row in verdicts if row["edge"] and row["edge"]["type"] == kind] for kind in PAIR_TYPES}
    total = sum(map(len, groups.values()))
    if total <= size:
        return [row for rows in groups.values() for row in rows]
    quotas = {kind: len(rows) * size / total for kind, rows in groups.items()}
    floor = int(size >= sum(bool(rows) for rows in groups.values()))
    counts = {kind: max(floor, int(quotas[kind])) if rows else 0 for kind, rows in groups.items()}
    while sum(counts.values()) < size:
        kind = max((k for k in groups if counts[k] < len(groups[k])), key=lambda k: (quotas[k] - counts[k], k))
        counts[kind] += 1
    while sum(counts.values()) > size:
        kind = max((k for k in groups if counts[k] > floor), key=lambda k: (counts[k] - quotas[k], k))
        counts[kind] -= 1
    rng = Random(seed)
    return [row for kind, rows in groups.items()
            for row in rng.sample(sorted(rows, key=lambda row: (row["a"], row["b"])), counts[kind])]


def write_review(path, selected, nodes, edges, verdicts, discarded, normalizations, failures, scope, connectivity,
                 full_articles=None):
    title = "阶段 2C 全量图谱抽取核对" if full_articles else "阶段 2B 试点抽取核对"
    lines = [f"# {title}", "", f"共 {len(selected)} 条法条。"]
    if "_partial_" in path.stem:
        lines.extend(["", "当前只包含可读取的缓存结果。图谱与连通性统计尚未完成。"])
    lines.extend(["", connectivity_markdown(connectivity)])
    sample = set(scope["original_pilot_ids"])
    questions = scope["test_gold_articles"]
    for article in selected:
        key = article["id"]
        provenance = (["原 40 条抽样"] if key in sample else []) + questions.get(key, [])
        lines.extend([f"## {article['cite']} · `{key}`", "", f"入样依据：{'、'.join(provenance)}。", "", "### 原文", ""])
        lines.extend(f"> {line}" for line in article["text"].splitlines())
        lines.extend(["", "### 节点与边", ""])
        related = [edge for edge in edges
                   if key in {edge["src"], edge["dst"], edge["source_article"], *edge.get("source_articles", [])}]
        for edge in related:
            src, dst = edge["src"], edge["dst"]
            props = {field: value for field, value in edge.items() if field not in {"id", "src", "dst", "type", "evidence"}}
            lines.append(f"- `{edge['type']}` `{src}` → `{dst}` · `{json.dumps(props, ensure_ascii=False)}`")
            if "evidence" in edge:
                evidence = edge["evidence"].replace("\n", " ⏎ ")
                lines.append(f"  - 证据「{evidence}」")
            for node in (nodes[n] for n in (src, dst) if n in nodes):
                details = {k: v for k, v in node.items() if k not in ("id", "source_articles")}
                lines.append(f"  - 节点 `{json.dumps(details, ensure_ascii=False)}`")
        if not related:
            lines.append("- 无新增关联。")
        lines.extend(["", "### 法条对候选判定", ""])
        matches = [row for row in verdicts if key in (row["a"], row["b"])]
        lines.extend(verdict_line(row) for row in matches)
        if not matches:
            lines.append("- 本试点没有该条的候选判定。")
        diagnostics = [row for row in discarded + normalizations if row["article"] == key]
        diagnostics += [row for row in failures if row["key"] == key]
        if diagnostics:
            lines.extend(["", "### 丢弃、格式规范化和请求异常", ""])
            lines.extend(f"- `{json.dumps(row, ensure_ascii=False)}`" for row in diagnostics)
        lines.append("")
    if full_articles:
        lines.extend(["## 法条对关系分层抽样", "", "在已入图关系中按类型比例抽样，固定随机种子 42。", ""])
        for row in stratified_pair_sample(verdicts):
            edge = row["edge"]
            lines.extend([f"### {edge['type']} · {edge['src']} → {edge['dst']}", "", verdict_line(row), ""])
            for key in (edge["src"], edge["dst"]):
                article = full_articles[key]
                lines.extend([f"**{article['cite']}**", ""])
                lines.extend(f"> {line}" for line in article["text"].splitlines())
                lines.append("")
    atomic_write(path, "\n".join(lines))
