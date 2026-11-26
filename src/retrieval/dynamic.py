from collections import defaultdict
from math import fsum, log1p

from .corpus import read_jsonl
from .graph import DATA
from .intent import INTENTS
from .kg import KG_PER_SEED, KG_SEEDS

DYNAMIC_MODE = "hybrid_dynamic_rrf"
ORACLE_MODE = "hybrid_dynamic_oracle"
FLAT_MODE = "hybrid_dynamic_no_layers"
ALL_INTENTS_MODE = "hybrid_dynamic_no_intent"
UNLIMITED_MODE = "hybrid_dynamic_no_degree_cap"
NO_BUDGET_MODE = "hybrid_dynamic_no_budget"
DYNAMIC_MODES = (DYNAMIC_MODE, ORACLE_MODE, FLAT_MODE, ALL_INTENTS_MODE, UNLIMITED_MODE, NO_BUDGET_MODE)
DEGREE_CAP = 20
DEGREE_OPTIONS = (10, 20, 30)
BUDGET = 1
BUDGET_OPTIONS = (1, 2, 3)
DIRECT = {"CITES", "ELABORATES", "SANCTIONS"}
BRIDGE_FOR_INTENT = {
    "consequence": "PROVIDES", "condition": "APPLIES_WHEN", "procedure": "GOVERNS",
    "calculation": "ABOUT", "definition": "ABOUT",
}
BRIDGES = set(BRIDGE_FOR_INTENT.values())


class DynamicGraph:
    def __init__(self, edges, eligible_ids):
        self.direct = defaultdict(list)
        self.bridges = defaultdict(list)
        self.members = defaultdict(dict)
        self.steps = defaultdict(list)
        self.superseded_by = defaultdict(set)
        for edge in edges:
            kind, src, dst = (edge[key] for key in ("type", "src", "dst"))
            if kind == "NEXT_STEP":
                self.steps[src].append(dst)
            elif kind in BRIDGES and src in eligible_ids:
                self.bridges[src].append((kind, dst))
                self.members[kind, dst][src] = edge.get("role")
            elif src in eligible_ids and dst in eligible_ids:
                if kind in DIRECT:
                    layer = 1 if kind == "CITES" else 2
                    score = 1.0 if layer == 1 else edge.get("confidence", 0.0)
                    self.direct[src].append((dst, kind, layer, score))
                    self.direct[dst].append((src, kind, layer, score))
                elif kind == "SUPERSEDES":
                    self.superseded_by[dst].add(src)

    @classmethod
    def load(cls, eligible_ids, data=DATA):
        references = read_jsonl(data / "edges_refs.jsonl")
        citations = [{**edge, "type": "CITES"} for edge in references if edge["resolved"]]
        return cls(citations + read_jsonl(data / "kg" / "edges.jsonl"), set(eligible_ids))

    def bridge_paths(self, kind, node, degree_cap, origin=None):
        members = self.members.get((kind, node), {})
        degree = len(members)
        if not degree or (degree_cap is not None and degree > degree_cap):
            return
        score = 1 / log1p(degree)
        for target, role in members.items():
            path = {"layer": 3, "relation": kind, "node": node, "degree": degree, "score": score}
            if origin is not None:
                path.update({"relation": "NEXT_STEP", "source_node": origin, "target_relation": kind})
            if role is not None:
                path["role"] = role
            yield target, path

    def paths(self, seed, intents, degree_cap):
        kinds = {BRIDGE_FOR_INTENT[intent] for intent in intents}
        for target, kind, layer, score in self.direct.get(seed, ()):
            if kind != "SANCTIONS" or "consequence" in intents:
                yield target, {"layer": layer, "relation": kind, "score": score}
        for kind, node in self.bridges.get(seed, ()):
            if kind not in kinds:
                continue
            yield from self.bridge_paths(kind, node, degree_cap)
            if kind == "GOVERNS" and (degree_cap is None or len(self.members[kind, node]) <= degree_cap):
                for next_node in self.steps.get(node, ()):
                    yield from self.bridge_paths(kind, next_node, degree_cap, origin=node)

    def expand(self, hybrid_ids, intents, *, seeds=KG_SEEDS, per_seed=KG_PER_SEED,
               degree_cap=DEGREE_CAP, flat=False, budget=None):
        """budget=None 为 v0.1 每种子配额；budget=M 为 v0.2 证据预算。"""
        hybrid_rank = {article: rank for rank, article in enumerate(hybrid_ids)}
        best, provenance, cited = {}, defaultdict(list), set()

        def path_key(path):
            define = "definition" in intents and path.get("role") == "define"
            return path["layer"], -int(define), -path["score"]

        for seed_rank, seed in enumerate(hybrid_ids[:seeds]):
            by_target = defaultdict(list)
            for target, path in self.paths(seed, intents, degree_cap):
                if target != seed and target in hybrid_rank:
                    by_target[target].append(path)
            ranked = []
            for target, paths in by_target.items():
                paths.sort(key=path_key)
                strongest = paths[0]
                if strongest["layer"] == 1:
                    cited.add(target)
                layer = None if flat else strongest["layer"]
                score = fsum(p["score"] for p in paths) if flat else strongest["score"]
                priority = (0, 0, -score) if flat else path_key(strongest)
                ranked.append(((*priority, hybrid_rank[target]), target, {
                    "seed_id": seed, "layer": layer, "score": score, "paths": paths,
                }))
            ranked.sort(key=lambda row: row[0])
            for rank, target, record in (ranked if budget is not None else ranked[:per_seed]):
                key = (*rank[:3], seed_rank, rank[-1])
                best[target] = min(key, best.get(target, key))
                provenance[target].append((key, record))
        order = sorted(best, key=best.__getitem__)
        if budget is not None:
            if flat:
                # 不分层时无法区分第 1 层，只保证与 D 相同的列表长度。
                order = order[:len(cited) + budget]
            else:
                order = ([t for t in order if best[t][0] == 1]
                         + [t for t in order if best[t][0] != 1][:budget])
        return {
            target: [record for _, record in sorted(provenance[target], key=lambda row: row[0])]
            for target in order
        }

    def apply_supersedes(self, ranking, k):
        top = {row["id"] for row in ranking[:k]}
        kept, demoted = [], []
        for row in ranking[:k]:
            newer = self.superseded_by.get(row["id"], set()) & top
            if newer:
                demoted.append({**row, "superseded_by": sorted(newer)})
            else:
                kept.append(row)
        return kept + demoted + ranking[k:]

    def expand_mode(self, hybrid_ids, intents, mode, *, seeds=KG_SEEDS, degree_cap=DEGREE_CAP, budget=BUDGET):
        return self.expand(hybrid_ids, INTENTS if mode == ALL_INTENTS_MODE else intents, seeds=seeds,
                           degree_cap=None if mode == UNLIMITED_MODE else degree_cap, flat=mode == FLAT_MODE,
                           budget=None if mode == NO_BUDGET_MODE else budget)
