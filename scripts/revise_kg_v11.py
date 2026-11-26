import argparse
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path
from random import Random

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dotenv import load_dotenv

from src.kg.api import CachedCalls, DeepSeek, RequestFailed, atomic_write, call_summary, now, write_json
from src.kg.connectivity import check_questions
from src.kg.extraction import SPECS, limits, term_error
from src.kg.output import add_extracted, degree_stats, identify_edges, write_jsonl
from src.kg.rules import node_id
from src.kg.v11_review import (
    RELATIONS, execute_jobs, extraction_terms, indexed_edges, item_coverage, list_jobs, missing_jobs, pair_jobs,
    keep_elaboration, normalized_pair, remaining_list_jobs,
)
from src.kg.v11_rules import deduplicate, rule_fixes, sync_sources
from src.retrieval.corpus import read_jsonl

ROOT = Path(__file__).resolve().parents[1]
TITLES = {
    1: "列举项补抽", 2: "缺失类别补抽", 3: "协商程序筛选", 4: "规则 ABOUT 消歧",
    5: "同类型同端点去重", 6: "原则条文复判", 7: "ELABORATES 方向", 8: "兜底罚则",
}


def prioritize_items(article, group, new_edges, maximum):
    listed = [p for p in article["paragraphs"] if p["status"] == "valid" and len(p["items"]) >= 3]
    representatives, optional_old, optional_new = {}, [], []
    for edge, extra in [(e, optional_old) for e in group] + [(e, optional_new) for e in new_edges]:
        slot = next(((p["no"], item) for p in listed for item in item_coverage([edge], p)), None)
        if slot is None:
            extra.append(edge)
        elif slot not in representatives:
            representatives[slot] = edge
        elif (article["id"] == "ldzytjzcf:49" and slot == (1, 6)
              and all(word in edge["dst"] for word in ("索贿受贿", "徇私舞弊", "枉法裁决"))):
            optional_old.append(representatives[slot])
            representatives[slot] = edge
        else:
            extra.append(edge)
    optional_old.sort(key=lambda edge: (
        any(item_coverage([edge], p) for p in listed)
        or (edge.get("item") is None and any(word in edge["evidence"] for word in ("下列", "以下")))
    ))
    selected = {id(edge) for edge in [*representatives.values(), *optional_old, *optional_new][:maximum]}
    return ([edge for edge in group if id(edge) in selected],
            [edge for edge in new_edges if id(edge) in selected])


def apply_terms(job, terms, index, articles, nodes, canonical, discarded):
    _, _, _, article_id, buckets, locations = job
    article = articles[article_id]
    for bucket in buckets:
        label, relation, *_ = SPECS[bucket]
        group = index[article_id, relation]
        if locations is None and group:
            continue
        edge_keys = {(e["dst"], e["paragraph"], e["item"], e["evidence"]) for e in group}
        added = []
        for term in (row for row in terms if row["label"] == label):
            name = canonical.get((label, term["name"]), term["name"])
            if name != term["name"]:
                term = {**term, "name": name}
            if reason := term_error(article, bucket, term):
                discarded.append({"article": article_id, "reason": reason, "term": term})
                continue
            key = (node_id(label, name), term["paragraph"], term["item"], term["evidence"])
            if key not in edge_keys:
                edge_keys.add(key)
                added.append(term)
        if not added:
            continue
        new_edges = []
        updated, _ = add_extracted([], new_edges, added)
        max_terms = limits(article)[bucket]
        if locations is not None:
            kept, additions = prioritize_items(article, group, new_edges, max_terms)
        else:
            kept, additions = group, new_edges[:max_terms]
        for rows, selected, reason in (
            (group, kept, "existing_edge_replaced_at_article_limit"),
            (new_edges, additions, "supplement_article_limit"),
        ):
            for edge in rows:
                if edge not in selected:
                    discarded.append({"article": article_id, "reason": reason, "edge": edge})
        index[article_id, relation] = [*kept, *additions]
        # Preserve existing node-level attributes while updating aliases for any reused names.
        for key in {edge["dst"] for edge in additions}:
            node = updated[key]
            if key not in nodes:
                nodes[key] = node
            else:
                nodes[key] = {**nodes[key], "aliases": sorted(set(nodes[key]["aliases"]) | set(node["aliases"]))}


def write_review(path, changes, articles):
    rng = Random(42)
    lines = [
        "# 阶段 3A 图谱 v1.1 人工核对材料", "",
        "固定随机种子 42。每项在实际修正实例中等概率抽取 5 个，不足 5 个全列。"
        "补抽实例以单法条的关系类别为单位，其余以边或重复组为单位。各节为该步骤执行前后状态。", "",
    ]
    for number, title in TITLES.items():
        cases = changes[number]
        samples = rng.sample(cases, 5) if len(cases) > 5 else cases
        lines.extend([f"## {number}. {title}（{len(samples)}/{len(cases)}）", ""])
        for before, after in samples:
            endpoints = sorted({edge[field] for edge in before + after for field in ("src", "dst")
                                if edge[field] in articles})
            lines.extend([f"### {'、'.join(endpoints)}", ""])
            for key in endpoints:
                article = articles[key]
                lines.extend([f"**{article['cite']}**", ""])
                lines.extend(f"> {line}" for line in article["text"].splitlines())
                lines.append("")
            for heading, rows in (("修正前", before), ("修正后", after)):
                lines.extend([f"**{heading}**", ""])
                for row in rows:
                    details = {key: value for key, value in row.items() if key != "id"}
                    lines.append(f"- `{json.dumps(details, ensure_ascii=False)}`")
                if not rows:
                    lines.append("- 无")
                lines.append("")
    atomic_write(path, "\n".join(lines))


def revise(data, previous, api):
    kg = data / "kg"
    log = json.loads((previous / "build_log.json").read_text(encoding="utf-8"))
    if log["schema"] != "0.3" or log["mode"] != "full" or log["status"] != "complete" or "v11" in log:
        raise ValueError("--previous 必须指向已完成的阶段 2C 全量图谱。")
    articles = {row["id"]: row for row in read_jsonl(data / "articles.jsonl")}
    references = read_jsonl(data / "edges_refs.jsonl")
    questions = read_jsonl(data / "testset" / "cross_draft.jsonl")
    synonyms = json.loads((kg / "synonyms.json").read_text(encoding="utf-8"))
    nodes = {row["id"]: row for row in read_jsonl(previous / "nodes.jsonl")}
    old_edges = read_jsonl(previous / "edges.jsonl")
    base_index = indexed_edges(old_edges)
    index = indexed_edges(old_edges)
    canonical = {(row["label"], row["from"]): row["to"] for row in log["align"]["merges"]}
    changes, calls, discarded, decisions = defaultdict(list), [], [], {}
    about_counts, failures = Counter(), []

    listing, plans = list_jobs(articles, index)
    missing = missing_jobs(articles, index)
    recheck = pair_jobs(articles, old_edges)
    def run_phase(jobs):
        if jobs:
            print(f"{jobs[0][0]} 复核 {len(jobs)} 个请求。", flush=True)
        for job, response in execute_jobs(jobs, api, calls):
            stage, key, _, target, *_ = job
            value = response["value"]
            if value is None:
                failures.append({"stage": stage, "key": key, "failure": response["failure"],
                                 "errors": response.get("errors", [])})
                continue
            try:
                if stage == "v11_elaborates":
                    pair = job[4]
                    keep, reason = keep_elaboration(value, pair)
                    decisions[target] = {"src": pair["src"], "dst": pair["dst"], "keep": keep,
                                         "result": value, "reason": reason}
                else:
                    terms, rejected = extraction_terms(job, value, articles[target])
                    discarded.extend(rejected)
                    apply_terms(job, terms, index, articles, nodes, canonical, discarded)
            except ValueError as error:
                failures.append({"stage": stage, "key": key, "failure": str(error)})
        if failures:
            details = {"failed": failures, "api": call_summary(row for _, _, row in calls)}
            raise RequestFailed(json.dumps(details, ensure_ascii=False))

    run_phase(listing)
    retry = remaining_list_jobs(articles, index, plans)
    run_phase(retry)
    listed_index = {key: list(rows) for key, rows in index.items()}
    run_phase(missing)
    run_phase(recheck)
    for key in sorted(index):
        before, after, final = base_index.get(key, []), listed_index.get(key, []), index[key]
        if before != after:
            changes[1].append((before, after))
        if after != final:
            changes[2].append((after, final))

    for plan in plans:
        key, bucket = plan["article"], plan["bucket"]
        p = next(p for p in articles[key]["paragraphs"] if p["no"] == plan["paragraph"])
        plan["after"] = sorted(item_coverage(index[key, RELATIONS[bucket]], p))

    edges = []
    for group in index.values():
        for edge in group:
            if edge["type"] == "ELABORATES":
                decision = decisions.get(edge["id"])
                if decision and not decision["keep"]:
                    changes[6].append(([edge], []))
                    continue
                corrected = normalized_pair(edge, articles)
                if decision:
                    corrected = {**corrected, "reason": decision["reason"],
                                 "confidence": decision["result"]["confidence"]}
                if corrected["src"] != edge["src"]:
                    changes[7].append(([edge], [corrected]))
                elif corrected != edge:
                    changes[6].append(([edge], [corrected]))
                edge = corrected
            edges.append(edge)

    edges = rule_fixes(edges, nodes, articles, synonyms, changes, about_counts)
    edges = deduplicate(edges, changes)
    order = {edge["id"]: loc for loc, edge in enumerate(old_edges)}
    edges.sort(key=lambda edge: order.get(edge.get("id"), len(order)))
    edges = identify_edges([{key: value for key, value in edge.items() if key != "id"} for edge in edges])
    nodes = sync_sources(nodes, edges)
    stats = {str(number): {"instances": len(changes[number])} for number in TITLES}
    for number in (1, 2):
        cases = changes[number]
        affected = {edge["src"] for before, after in cases for edge in before + after}
        stats[str(number)].update({
            "supplemented_articles": len(affected),
            "items_before_in_changed_groups": sum(len(before) for before, _ in cases),
            "items_after_in_changed_groups": sum(len(after) for _, after in cases),
            "new_extractions": sum(sum(edge not in before for edge in after) for before, after in cases),
        })
    stats["1"].update({"listed_paragraphs": len(plans),
                       "checked_articles": len({job[3] for job in listing}),
                       "checked_requests": len(listing) + len(retry), "retry_requests": len(retry),
                       "item_slots": sum(row["item_count"] for row in plans),
                       "covered_before": sum(len(row["before"]) for row in plans),
                       "covered_after": sum(len(row["after"]) for row in plans), "plans": plans})
    stats["2"].update({"checked_articles": len(missing),
                       "checked_categories": dict(Counter(bucket for job in missing for bucket in job[4]))})
    stats["3"]["removed"] = len(changes[3])
    stats["4"].update({key: about_counts[key] for key in (
        "redirected", "removed", "redirected_to_existing_link", "retained_independent_generic_hit"
    )})
    stats["5"]["removed"] = sum(len(before) - 1 for before, _ in changes[5])
    stats["6"].update({"checked": len(decisions), "revoked": sum(not row["keep"] for row in decisions.values()),
                       "min_confidence": 0.8, "decisions": decisions})
    stats["7"]["reversed"] = len(changes[7])
    stats["8"]["removed"] = len(changes[8])

    connectivity = check_questions(questions, references, edges)
    pairs = [p for row in connectivity for p in row["pairs"]]
    old_nodes = {**log["nodes"], "Law": len({a["slug"] for a in articles.values()}), "Article": len(articles)}
    old_edge_counts = {**log["edges"], "CONTAINS": len(articles), "CITES": sum(ref["resolved"] for ref in references)}
    node_counts, edge_counts = (Counter(row[field] for row in rows)
                               for rows, field in ((nodes.values(), "label"), (edges, "type")))
    log.update({
        "built_at": now(),
        "nodes": {key: node_counts.get(key, old_nodes[key]) if key in ("Law", "Article")
                  else node_counts[key] for key in old_nodes},
        "edges": {key: old_edge_counts[key] if key in ("CONTAINS", "CITES") else edge_counts[key]
                  for key in old_edge_counts},
        "rule_about_edges": sum(row.get("source") == "rule" and row["type"] == "ABOUT" for row in edges),
        "degrees": degree_stats(nodes, edges), "connectivity": connectivity,
        "v11": {"model": api.model, "temperature": 0, "steps": stats, "discarded": discarded,
                "base_nodes": old_nodes, "base_edges": old_edge_counts,
                "connectivity": {"questions": len(connectivity), "pairs": len(pairs),
                                 "cites": sum(bool(pair["cites"]) for pair in pairs),
                                 "graph": sum(bool(pair["graph"]) for pair in pairs)},
                "api": call_summary(row for _, _, row in calls),
                "api_by_stage": {stage: call_summary(row for kind, _, row in calls if kind == stage)
                                 for stage in ("v11_list", "v11_list_retry", "v11_missing", "v11_elaborates")}},
    })
    write_jsonl(kg / "nodes.jsonl", sorted(nodes.values(), key=lambda node: node["id"]))
    write_jsonl(kg / "edges.jsonl", edges)
    write_review(kg / "v11_review.md", changes, articles)
    write_json(kg / "build_log.json", log)
    print(json.dumps({"nodes": log["nodes"], "edges": log["edges"], "connectivity": log["v11"]["connectivity"],
                      "api": log["v11"]["api"]}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="用定向复核将阶段 2C 全量图谱更新至 v1.1")
    parser.add_argument("--previous", required=True, type=Path, help="阶段 2C 节点、边及构建日志目录")
    parser.add_argument("--cache-only", action="store_true", help="只读取 v1.1 复核缓存")
    args = parser.parse_args()
    data = ROOT / "data"
    load_dotenv(ROOT / ".env")
    key = os.getenv("DEEPSEEK_API_KEY")
    if not args.cache_only and not key:
        parser.error("缺少 DEEPSEEK_API_KEY 环境变量。")
    api = CachedCalls(DeepSeek(key), data / "kg" / "raw" / "v0.3", allow_network=not args.cache_only)
    try:
        revise(data, args.previous, api)
    except RequestFailed as error:
        parser.exit(1, f"v1.1 定向复核未完成。{error}\n")


if __name__ == "__main__":
    main()
