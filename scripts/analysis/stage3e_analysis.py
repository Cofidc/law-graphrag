"""阶段 3E：对已落盘的测试集评测结果做二次分析。

只读 data/eval/test_v1/ 下的评测输出、data/testset/、data/edges_refs.jsonl 与 data/kg/edges.jsonl。
不导入 src/ 下的检索、Neo4j 或 API 模块；图扩展候选的重建逻辑照抄 src/retrieval/dynamic.py
（v0.2，度数上限 20，M=1），并用已保存的第三路长度和前 10 中的预算候选逐题校验。

用法：python scripts/analysis/stage3e_analysis.py [--eval data/eval/test_v1/eval_test.txt] > 输出.md
"""
import argparse
import json
from collections import Counter, defaultdict
from math import log1p
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
MODES = ("hybrid", "hybrid_graph_rrf", "hybrid_kg_rrf", "hybrid_dynamic_rrf", "hybrid_dynamic_oracle",
         "hybrid_dynamic_no_layers", "hybrid_dynamic_no_intent", "hybrid_dynamic_no_degree_cap",
         "hybrid_dynamic_no_budget")
SHORT = dict(zip(MODES, ("A", "B", "C", "D", "D*", "D−分层", "D−意图", "D−度数", "D−预算")))
TYPES = ("single", "cross", "procedure")
DEGREE_CAP, SEEDS = 20, 5
BRIDGE_FOR_INTENT = {"consequence": "PROVIDES", "condition": "APPLIES_WHEN", "procedure": "GOVERNS",
                     "calculation": "ABOUT", "definition": "ABOUT"}
BRIDGES = set(BRIDGE_FOR_INTENT.values())
DIRECT = {"CITES", "ELABORATES", "SANCTIONS"}


def read_jsonl(path):
    with open(path, encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def load_eval(path):
    rows, summary = [], None
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            if line.startswith('{"qid"'):
                rows.append(json.loads(line))
            elif line.startswith('{"summary"'):
                summary = json.loads(line)
    return rows, summary


class Graph:
    """与 src/retrieval/dynamic.py 的 DynamicGraph 相同的建图与一跳/中间节点路径规则。"""

    def __init__(self):
        eligible = {row["id"] for row in read_jsonl(DATA / "articles.jsonl")}
        refs = [{**e, "type": "CITES"} for e in read_jsonl(DATA / "edges_refs.jsonl") if e["resolved"]]
        edges = refs + read_jsonl(DATA / "kg" / "edges.jsonl")
        self.eligible = eligible
        self.direct, self.bridges = defaultdict(list), defaultdict(list)
        self.members, self.steps = defaultdict(dict), defaultdict(list)
        self.undirected = defaultdict(set)  # 两跳可达性：全部关系，不分方向
        for e in edges:
            kind, src, dst = e["type"], e["src"], e["dst"]
            self.undirected[src].add((kind, dst))
            self.undirected[dst].add((kind, src))
            if kind == "NEXT_STEP":
                self.steps[src].append(dst)
            elif kind in BRIDGES and src in eligible:
                self.bridges[src].append((kind, dst))
                self.members[kind, dst][src] = e.get("role")
            elif src in eligible and dst in eligible and kind in DIRECT:
                layer = 1 if kind == "CITES" else 2
                score = 1.0 if layer == 1 else e.get("confidence", 0.0)
                self.direct[src].append((dst, kind, layer, score))
                self.direct[dst].append((src, kind, layer, score))

    def degree(self, kind, node):
        return len(self.members.get((kind, node), {}))

    def bridge_paths(self, kind, node, cap, origin=None):
        members = self.members.get((kind, node), {})
        d = len(members)
        if not d or (cap is not None and d > cap):
            return
        for target, role in members.items():
            path = {"layer": 3, "relation": kind, "node": node, "degree": d, "score": 1 / log1p(d)}
            if origin is not None:
                path.update({"relation": "NEXT_STEP", "source_node": origin})
            if role is not None:
                path["role"] = role
            yield target, path

    def paths(self, seed, intents, cap=DEGREE_CAP):
        kinds = {BRIDGE_FOR_INTENT[i] for i in intents}
        for target, kind, layer, score in self.direct.get(seed, ()):
            if kind != "SANCTIONS" or "consequence" in intents:
                yield target, {"layer": layer, "relation": kind, "score": score}
        for kind, node in self.bridges.get(seed, ()):
            if kind not in kinds:
                continue
            yield from self.bridge_paths(kind, node, cap)
            if kind == "GOVERNS" and (cap is None or self.degree(kind, node) <= cap):
                for nxt in self.steps.get(node, ()):
                    yield from self.bridge_paths(kind, nxt, cap, origin=node)

    def candidates(self, seeds, intents):
        """返回 {目标: (排序键去掉混合名次, 最强路径, 种子)}；键 = (层, -define, -分, 种子名次)。"""
        best = {}
        for seed_rank, seed in enumerate(seeds):
            by_target = defaultdict(list)
            for target, path in self.paths(seed, intents):
                if target != seed and target in self.eligible:
                    by_target[target].append(path)
            for target, paths in by_target.items():
                def key(p):
                    define = "definition" in intents and p.get("role") == "define"
                    return p["layer"], -int(define), -p["score"]
                strongest = min(paths, key=key)
                k = (*key(strongest), seed_rank)
                if target not in best or k < best[target][0]:
                    best[target] = (k, strongest, seed)
        return best

    def two_hop(self, seed, target):
        """seed 与 target 在全部关系的无向图上两跳内的路径（直接相连或经一个中间点）。"""
        out = [(kind, None, None) for kind, node in self.undirected.get(seed, ()) if node == target]
        ends = defaultdict(set)
        for kind, node in self.undirected.get(target, ()):
            ends[node].add(kind)
        for kind, mid in self.undirected.get(seed, ()):
            if mid in ends and mid not in (seed, target):
                out.extend((kind, mid, k2) for k2 in ends[mid])
        return out


def fmt(value, digits=4):
    return "—" if value is None else f"{value:.{digits}f}"


def counted(rows):
    return [r for r in rows if r["gold_articles"]]


def ranks_in_top(row, mode):
    return [item["id"] for item in row[mode]["top"]]


def section_metrics(rows):
    rows = counted(rows)
    print(f"计入题数 {len(rows)}，标准法条共 {sum(len(r['gold_articles']) for r in rows)} 条。\n")
    print("| 模式 | 宏平均 Recall@10 | 微平均 Recall@10 | 宏平均 Recall@5 | 微平均 Recall@5 | MRR@10 | 前 10 无标准法条的题 |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    total = sum(len(r["gold_articles"]) for r in rows)
    for m in MODES:
        r10 = r5 = mrr = 0.0
        h10 = h5 = zero = 0
        for r in rows:
            gold, top = set(r["gold_articles"]), ranks_in_top(r, m)
            a10, a5 = len(gold & set(top[:10])), len(gold & set(top[:5]))
            h10, h5 = h10 + a10, h5 + a5
            r10 += a10 / len(gold)
            r5 += a5 / len(gold)
            first = next((i for i, a in enumerate(top[:10], 1) if a in gold), None)
            mrr += 1 / first if first else 0
            zero += first is None
        n = len(rows)
        print(f"| {SHORT[m]} | {r10/n:.4f} | {h10/total:.4f} | {r5/n:.4f} | {h5/total:.4f} | {mrr/n:.4f} | {zero} |")
    print()
    print("按题型（宏平均 Recall@10 / 微平均 Recall@10 / MRR@10）：\n")
    print("| 模式 | " + " | ".join(TYPES) + " |")
    print("|---|" + "---|" * len(TYPES))
    for m in MODES:
        cells = []
        for t in TYPES:
            sub = [r for r in rows if r["type"] == t]
            tot = sum(len(r["gold_articles"]) for r in sub)
            hits = [len(set(r["gold_articles"]) & set(ranks_in_top(r, m))) for r in sub]
            macro = sum(h / len(r["gold_articles"]) for h, r in zip(hits, sub)) / len(sub)
            mrr = 0.0
            for r in sub:
                top = ranks_in_top(r, m)
                first = next((i for i, a in enumerate(top, 1) if a in r["gold_articles"]), None)
                mrr += 1 / first if first else 0
            cells.append(f"{macro:.4f} / {sum(hits)/tot:.4f} / {mrr/len(sub):.4f}")
        print(f"| {SHORT[m]} | " + " | ".join(cells) + " |")
    print()


def pair(rows, x, y):
    """x 相对 y：x 命中而 y 未命中为补回，反之为挤掉。"""
    out = []
    for r in counted(rows):
        hx, hy = set(r[x]["hits"]), set(r[y]["hits"])
        if hx != hy:
            out.append((r, sorted(hx - hy), sorted(hy - hx)))
    return out


def section_pairs(rows):
    for x, y in (("hybrid_dynamic_rrf", "hybrid"), ("hybrid_dynamic_rrf", "hybrid_graph_rrf"),
                 ("hybrid_graph_rrf", "hybrid")):
        diffs = pair(rows, x, y)
        print(f"#### {SHORT[x]} 相对 {SHORT[y]}\n")
        print("| 题 | 题型 | 标准法条数 | 补回 | 挤掉 | Recall 变化 |")
        print("|---|---|---:|---|---|---:|")
        for r, rec, lost in diffs:
            delta = r[x]["recall"] - r[y]["recall"]
            print(f"| {r['qid']} | {r['type']} | {len(r['gold_articles'])} | {' '.join(rec) or '—'} | "
                  f"{' '.join(lost) or '—'} | {delta:+.4f} |")
        print("\n| 题型 | 题数 | 胜题 | 负题 | 一补一挤 | 补回条数 | 挤掉条数 | 宏平均差 |")
        print("|---|---:|---:|---:|---:|---:|---:|---:|")
        for t in (*TYPES, "全部"):
            sub = [r for r in counted(rows) if t == "全部" or r["type"] == t]
            ds = [d for d in diffs if t == "全部" or d[0]["type"] == t]
            win = sum(1 for _, a, b in ds if a and not b)
            lose = sum(1 for _, a, b in ds if b and not a)
            both = sum(1 for _, a, b in ds if a and b)
            gap = sum(r[x]["recall"] - r[y]["recall"] for r in sub) / len(sub)
            print(f"| {t} | {len(sub)} | {win} | {lose} | {both} | {sum(len(a) for _, a, _ in ds)} | "
                  f"{sum(len(b) for _, _, b in ds)} | {gap:+.4f} |")
        print()


def reconstruct(rows, graph):
    """逐题重建 D 的第 1 层与预算候选，并与已保存的结果校验。"""
    result = {}
    mismatch_len, mismatch_pick, unknown = [], [], []
    for r in rows:
        seeds = ranks_in_top(r, "hybrid")[:SEEDS]
        hybrid_top = ranks_in_top(r, "hybrid")
        intents = set(r["intent_prediction"]["intents"])
        cands = graph.candidates(seeds, intents)
        layer1 = {t for t, (k, _, _) in cands.items() if k[0] == 1}
        rest = {t: v for t, v in cands.items() if v[0][0] != 1}
        saved_third = r["hybrid_dynamic_rrf"]["third"]
        if saved_third != len(layer1) + min(1, len(rest)):
            mismatch_len.append(r["qid"])
        # 预算 M=1 选中者：键最小者；只有混合名次可破的并列，用已保存的混合前 10 尽量判定
        pick, tied = None, []
        if rest:
            low = min(v[0] for v in rest.values())
            tied = sorted(t for t, v in rest.items() if v[0] == low)
            if len(tied) == 1:
                pick = tied[0]
            else:
                in_top = [t for t in hybrid_top if t in tied]
                pick = in_top[0] if in_top else None
        saved = [i["id"] for i in r["hybrid_dynamic_rrf"]["top"]
                 if "expansions" in i and i["expansions"][0]["layer"] != 1]
        if saved:
            if pick is None:
                pick = saved[0]
            elif saved[0] != pick:
                mismatch_pick.append((r["qid"], pick, saved[0]))
        if rest and pick is None:
            unknown.append((r["qid"], tied))
        result[r["qid"]] = {"seeds": seeds, "intents": intents, "cands": cands, "layer1": layer1,
                            "rest": rest, "pick": pick, "tied": tied, "pick_in_top": bool(saved)}
    return result, mismatch_len, mismatch_pick, unknown


def describe(path, seed):
    text = f"种子 `{seed}`，第 {path['layer']} 层 `{path['relation']}`"
    if path.get("node"):
        src = f"`{path['source_node']}` → " if path.get("source_node") else ""
        text += f" 经 {src}`{path['node']}`（d={path['degree']}）"
    elif path["relation"] != "CITES":
        text += f"（置信度 {path['score']}）"
    return text


def section_composition(rows, rec):
    print("#### 重建校验\n")
    _, bad_len, bad_pick, unknown = rec
    data = rec[0]
    print(f"- 第三路长度：重建值与已保存值不一致的题 {len(bad_len)} 道 {bad_len or ''}")
    print(f"- 预算选中者：与已保存前 10 中的预算候选不一致的题 {len(bad_pick)} 道 {bad_pick or ''}")
    print(f"- 预算选中者无法唯一确定（并列且都不在混合前 10）的题 {len(unknown)} 道："
          + ("；".join(f"{q}（并列 {len(t)} 个）" for q, t in unknown) or "无"))
    print()
    l1 = sum(len(v["layer1"]) for v in data.values())
    budget = sum(1 for v in data.values() if v["rest"])
    total = sum(r["hybrid_dynamic_rrf"]["third"] for r in rows)
    print(f"#### 第三路构成（{len(rows)} 题）\n")
    print("| 层 | 条数 | 占第三路 | 平均每题 |\n|---|---:|---:|---:|")
    print(f"| 第 1 层 `CITES` | {l1} | {l1/total:.1%} | {l1/len(rows):.2f} |")
    print(f"| 第 2/3 层（预算 M=1） | {budget} | {budget/total:.1%} | {budget/len(rows):.2f} |")
    print(f"| 合计 | {total} | 100% | {total/len(rows):.2f} |\n")
    no_l1 = sum(1 for v in data.values() if not v["layer1"])
    print(f"没有第 1 层候选的题：{no_l1} 道；有第 2/3 层候选（预算名额被占用）的题：{budget} 道。\n")
    kinds, gold_pick, in_top = Counter(), Counter(), Counter()
    for r in rows:
        v = data[r["qid"]]
        if v["pick"] is None:
            if v["rest"]:
                kinds["（无法确定）"] += 1
            continue
        path = v["rest"][v["pick"]][1]
        label = f"第 {path['layer']} 层 {path['relation']}"
        kinds[label] += 1
        gold_pick[label] += v["pick"] in r["gold_articles"]
        in_top[label] += v["pick_in_top"]
    print("| 预算名额占用 | 题数 | 选中标准法条 | 进入 D 前 10 |\n|---|---:|---:|---:|")
    for label, n in kinds.most_common():
        print(f"| {label} | {n} | {gold_pick[label]} | {in_top[label]} |")
    print()
    pool = Counter()
    for v in data.values():
        for t, (k, path, _) in v["rest"].items():
            pool[f"第 {path['layer']} 层 {path['relation']}"] += 1
    print("第 2/3 层候选池（预算前，全部题合计）：" + "，".join(f"{k} {n}" for k, n in pool.most_common()) + "。\n")


def section_misses(rows, rec, graph):
    data = rec[0]
    cats = defaultdict(list)
    for r in counted(rows):
        v = data[r["qid"]]
        hybrid_top = ranks_in_top(r, "hybrid")
        d_top = ranks_in_top(r, "hybrid_dynamic_rrf")
        for gold in r["gold_articles"]:
            if gold in d_top:
                continue
            entry = {"qid": r["qid"], "type": r["type"], "gold": gold}
            if gold in hybrid_top:
                entry["note"] = f"混合第 {hybrid_top.index(gold) + 1} 名"
                cats["a"].append(entry)
            elif gold in v["layer1"]:
                k, path, seed = v["cands"][gold]
                entry["note"] = describe(path, seed)
                cats["a1"].append(entry)
            elif gold in v["rest"]:
                k, path, seed = v["rest"][gold]
                order = sorted(v["rest"], key=lambda t: v["rest"][t][0])
                entry["note"] = f"{describe(path, seed)}；第 2/3 层合并序约第 {order.index(gold) + 1} / {len(order)}"
                if v["pick"] == gold:
                    entry["note"] += "；即预算选中者，进入第三路但仍在前 10 外"
                    cats["b2"].append(entry)
                else:
                    cats["b"].append(entry)
            else:
                reasons = []
                for seed in v["seeds"]:
                    for k1, mid, k2 in graph.two_hop(seed, gold):
                        reasons.append(why(graph, v["intents"], seed, k1, mid, k2))
                if reasons:
                    entry["note"] = "；".join(sorted(set(reasons)))
                    cats["c"].append(entry)
                else:
                    cats["d"].append(entry)
    labels = {
        "a": "(a) 在混合检索前 10 内，被挤出 D 前 10",
        "a1": "(a′) 是第 1 层 `CITES` 候选，已进第三路，仍在前 10 外",
        "b": "(b) 在第 2/3 层候选中，没进预算 M=1",
        "b2": "(b′) 是预算选中者，已进第三路，仍在前 10 外",
        "c": "(c) 从种子两跳内可达，但不在 D 的候选中",
        "d": "(d?) 从种子两跳内不可达，且不在混合检索前 10（混合 11～30 名还是 30 名外无法判定）",
    }
    total = sum(len(v) for v in cats.values())
    print(f"D 在 {len(counted(rows))} 道计分题上未召回的标准法条共 {total} 条。\n")
    print("| 类别 | 条数 |\n|---|---:|")
    for key, label in labels.items():
        print(f"| {label} | {len(cats[key])} |")
    print()
    for key, label in labels.items():
        if not cats[key]:
            continue
        print(f"**{label}**\n")
        print("| 题 | 题型 | 法条 | 说明 |\n|---|---|---|---|")
        for e in cats[key]:
            print(f"| {e['qid']} | {e['type']} | `{e['gold']}` | {e.get('note', '')} |")
        print()


def why(graph, intents, seed, k1, mid, k2):
    if mid is None:
        if k1 in ("SUPERSEDES", "REPEALS"):
            return f"与种子 `{seed}` 直接 `{k1}`（该关系不参与扩展）"
        if k1 == "SANCTIONS":
            return f"与种子 `{seed}` 直接 `SANCTIONS`（意图无 consequence）"
        return f"与种子 `{seed}` 直接 `{k1}`"
    if mid in graph.eligible:
        return f"两跳法条链：`{seed}` —{k1}— `{mid}` —{k2}— 目标（D 只扩一跳）"
    if k1 != k2:
        return f"经 `{mid}` 但两端关系不同（{k1}/{k2}）"
    kinds = {BRIDGE_FOR_INTENT[i] for i in intents}
    d = graph.degree(k1, mid)
    if k1 not in kinds:
        return f"经 `{mid}`（{k1}，d={d}），意图未选该关系"
    if d > DEGREE_CAP:
        return f"经 `{mid}`（{k1}，d={d}），超过度数上限 20"
    return f"经 `{mid}`（{k1}，d={d}）"


def section_oos(rows):
    ins = [r for r in rows if r["type"] == "insufficient"]
    other = [r for r in rows if r["type"] != "insufficient"]
    print(f"- `insufficient` 判为 out_of_scope：{sum(r['intent_prediction']['out_of_scope'] for r in ins)} / {len(ins)}，"
          f"漏判 {[r['qid'] for r in ins if not r['intent_prediction']['out_of_scope']]}")
    wrong = [r for r in other if r["intent_prediction"]["out_of_scope"]]
    print(f"- 非 `insufficient` 误判：{len(wrong)} / {len(other)}")
    for t in TYPES:
        sub = [r for r in other if r["type"] == t]
        bad = [r["qid"] for r in sub if r["intent_prediction"]["out_of_scope"]]
        print(f"  - {t}：{len(bad)} / {len(sub)} = {len(bad)/len(sub):.1%} {bad}")
    print()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--eval", type=Path, default=DATA / "eval" / "test_v1" / "eval_test.txt")
    parser.add_argument("--sections", default="metrics,pairs,composition,misses,oos")
    args = parser.parse_args()
    args.eval = args.eval.resolve()
    rows, _ = load_eval(args.eval)
    wanted = set(args.sections.split(","))
    graph = Graph() if wanted & {"composition", "misses"} else None
    rec = reconstruct(rows, graph) if graph else None
    print(f"<!-- 来源：{args.eval.relative_to(ROOT).as_posix()}，{len(rows)} 题 -->\n")
    if "metrics" in wanted:
        print("### 宏平均、微平均与排序质量\n")
        section_metrics(rows)
    if "pairs" in wanted:
        print("### 逐题胜负\n")
        section_pairs(rows)
    if "composition" in wanted:
        print("### 第三路构成\n")
        section_composition(rows, rec)
    if "misses" in wanted:
        print("### 漏召归因（D）\n")
        section_misses(rows, rec, graph)
    if "oos" in wanted:
        print("### out_of_scope\n")
        section_oos(rows)


if __name__ == "__main__":
    main()
