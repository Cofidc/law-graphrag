from collections import defaultdict
from itertools import combinations

ARTICLE_LINKS = {"CITES", "ELABORATES", "SANCTIONS"}
BRIDGE_LINKS = {"ABOUT", "APPLIES_WHEN", "PROVIDES", "GOVERNS"}


def adjacency(edges, allowed):
    adjacent = defaultdict(set)
    for edge in edges:
        src, dst, kind = edge["src"], edge["dst"], edge["type"]
        if kind in allowed:
            adjacent[src].add((dst, kind, True))
            adjacent[dst].add((src, kind, False))
    return adjacent


def short_paths(adjacent, src, dst):
    paths = set()
    for middle, kind, forward in adjacent.get(src, ()):
        first = (src, kind, middle, forward)
        if middle == dst:
            paths.add((first,))
            continue
        for end, second_kind, second_forward in adjacent.get(middle, ()):
            if end != dst:
                continue
            if kind in BRIDGE_LINKS and (kind != second_kind or not forward or second_forward):
                continue
            if kind in ARTICLE_LINKS and second_kind not in ARTICLE_LINKS:
                continue
            paths.add((first, (middle, second_kind, end, second_forward)))
    return sorted(paths, key=lambda path: (len(path), path))


def check_questions(questions, references, edges):
    cites = [{**ref, "type": "CITES"} for ref in references if ref["resolved"]]
    baseline = adjacency(cites, {"CITES"})
    graph = adjacency(cites + edges, ARTICLE_LINKS | BRIDGE_LINKS)
    return [{
        "qid": question["qid"],
        "pairs": [{
            "src": src, "dst": dst,
            "cites": short_paths(baseline, src, dst),
            "graph": short_paths(graph, src, dst),
        } for src, dst in combinations(dict.fromkeys(question["gold_articles"]), 2)],
    } for question in questions]


def path_text(path):
    result = path[0][0]
    for _, kind, dst, forward in path:
        arrow = f" —{kind}→ " if forward else f" ←{kind}— "
        result += arrow + dst
    return result


def connectivity_markdown(results):
    lines = [
        "## 20 题标准法条两跳连通性", "",
        "边可双向遍历，箭头标记原始方向。路径最多两条边。可经全语料的法条或试点图谱中间节点。",
        "纯引用基线在同一口径下只用 CITES。扩充图使用 CITES、ELABORATES、SANCTIONS 及同类中间节点边。", "",
        "| 题号 | 标准法条对 | 仅 CITES | 扩充图 | 增加 |",
        "|---|---:|---:|---:|---:|",
    ]
    total = base_total = graph_total = 0
    for row in results:
        pairs = row["pairs"]
        base, graph = (sum(bool(p[key]) for p in pairs) for key in ("cites", "graph"))
        total += len(pairs)
        base_total += base
        graph_total += graph
        lines.append(f"| {row['qid']} | {len(pairs)} | {base} | {graph} | {graph - base} |")
    lines.extend([f"| 合计 | {total} | {base_total} | {graph_total} | {graph_total - base_total} |", ""])
    for row in results:
        lines.extend([f"### {row['qid']}", "", "| 法条对 | 仅 CITES 路径 | 扩充图路径 |", "|---|---|---|"])
        for pair in row["pairs"]:
            cites, graph = ("<br>".join(f"`{path_text(path)}`" for path in pair[key]) or "—"
                            for key in ("cites", "graph"))
            lines.append(f"| `{pair['src']}` ↔ `{pair['dst']}` | {cites} | {graph} |")
        lines.append("")
    return "\n".join(lines)
