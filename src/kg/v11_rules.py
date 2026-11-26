import re
from collections import defaultdict

from src.kg.connectivity import BRIDGE_LINKS
from src.kg.extraction import valid_text
from src.kg.rules import node_id

NEGOTIATION = re.compile(
    r"协商解决劳动争议|不愿协商|协商(?:解决)?不成|和解|"
    r"劳动争议[^；。\n]*协商解决|(?:集体合同|劳动合同)[^；。\n]*发生争议[^。\n]*协商"
)
CATCH_ALL = re.compile(
    r"(?:凡)?违反本(?:法|条例|规定)(?:规定)?[，,]?(?:构成犯罪的[，,]?)?"
    r"依法追究(?:其)?(?:刑事|法律)责任[。.]?"
)
NONCOMPETE_COMPENSATION = re.compile(
    r"竞业限制(?:(?!竞业限制|解除(?:或终止|或者终止)?劳动合同|终止劳动合同)[^。；;\n]){0,100}?经济补偿"
)


def is_catch_all(article):
    valid = [p for p in article["paragraphs"] if p["status"] == "valid"]
    return bool(valid) and all(not p["items"] and CATCH_ALL.fullmatch(p["text"].strip()) for p in valid)


def matching_spans(text, variants):
    for value in sorted(set(variants) - {""}, key=lambda value: (-len(value), value)):
        for match in re.finditer(re.escape(value), text):
            yield match.start(), match.end(), value


def rule_about_targets(edge, article, synonyms):
    name = edge["dst"].removeprefix("Concept:")
    variants = [name, *synonyms.get(name, [])]
    more_specific = {
        other: [other, *aliases] for other, aliases in synonyms.items()
        if other != name and any(short in long and short != long
                                 for short in variants for long in [other, *aliases] if short)
    }
    matches, changed = {}, False
    for p in article["paragraphs"]:
        if p["status"] != "valid":
            continue
        text = "\n".join([p["text"], *p["items"]])
        longer = [(s, e, raw, other) for other, forms in more_specific.items()
                  for s, e, raw in matching_spans(text, forms)]
        if name == "经济补偿":
            longer.extend((match.start(), match.end(), match[0], "竞业限制经济补偿")
                          for match in NONCOMPETE_COMPENSATION.finditer(text))
        for start, end, raw in matching_spans(text, variants):
            candidates = [span for span in longer if span[0] <= start < end <= span[1]
                          and span[1] - span[0] > end - start]
            if candidates:
                _, _, evidence, target = max(candidates, key=lambda row: (row[1] - row[0], row[3]))
                changed = True
            else:
                evidence, target = raw, name
            matches.setdefault(target, {**edge, "dst": node_id("Concept", target), "paragraph": p["no"],
                                         "item": None, "evidence": evidence})
    return list(matches.values()) if changed else [edge]


def rule_fixes(edges, nodes, articles, synonyms, changes, counts):
    input_keys = {(edge["src"], edge["type"], edge["dst"]) for edge in edges if edge.get("source") != "rule"}
    result = []
    for edge in edges:
        kind, src, dst = (edge[field] for field in ("type", "src", "dst"))
        if kind == "GOVERNS" and dst == "Procedure:协商" and not NEGOTIATION.search(valid_text(articles[src])):
            changes[3].append(([edge], []))
        elif kind == "SANCTIONS" and is_catch_all(articles[src]):
            changes[8].append(([edge], []))
        elif kind == "ABOUT" and edge.get("source") == "rule":
            replacement = rule_about_targets(edge, articles[src], synonyms)
            if replacement == [edge]:
                result.append(edge)
                continue
            corrected = [row for row in replacement if row["dst"] == dst or row["dst"] in nodes]
            result.extend(corrected)
            for row in corrected:
                if row["dst"] != dst:
                    counts["redirected"] += 1
                    if (src, kind, row["dst"]) in input_keys:
                        counts["redirected_to_existing_link"] += 1
            if not corrected:
                counts["removed"] += 1
            if any(row["dst"] == dst for row in corrected):
                counts["retained_independent_generic_hit"] += 1
            changes[4].append(([edge], corrected))
        else:
            result.append(edge)
    return result


def deduplicate(edges, changes):
    groups = defaultdict(list)
    for edge in edges:
        groups[edge["src"], edge["type"], edge["dst"]].append(edge)
    result = []
    for group in groups.values():
        if len(group) == 1:
            result.extend(group)
            continue
        preferred = min(group, key=lambda edge: (edge.get("source") == "rule", edge.get("role") != "define"))
        merged = dict(preferred)
        for field in ("paragraph", "item", "evidence", "actors", "bearers", "polarity"):
            if not any(field in row for row in group):
                continue
            values = []
            for row in group:
                value = row.get(field)
                if value is not None:
                    values.extend(value if isinstance(value, list) else [value])
            unique = sorted(set(values))
            merged[field] = unique[0] if field == "polarity" and len(unique) == 1 else unique
        result.append(merged)
        changes[5].append((group, [merged]))
    return result


def sync_sources(nodes, edges):
    sources = defaultdict(set)
    for edge in edges:
        if edge["type"] in BRIDGE_LINKS:
            sources[edge["dst"]].add(edge["src"])
        elif edge["type"] == "NEXT_STEP":
            for field in ("src", "dst"):
                sources[edge[field]].update(edge["source_articles"])
    return {
        key: {**node, "source_articles": sorted(sources[key])}
        for key, node in nodes.items() if sources[key] or node["label"] == "Procedure"
    }
