from src.kg.rules import node_id


def add_synonym_edges(articles, synonyms, nodes, edges):
    existing = {(edge["src"], edge["dst"]) for edge in edges if edge["type"] == "ABOUT"}
    additions = 0
    for article in articles:
        if article["status"] == "repealed":
            continue
        valid = [p for p in article["paragraphs"] if p["status"] == "valid"]
        for name, aliases in sorted(synonyms.items()):
            source, target = article["id"], node_id("Concept", name)
            if (source, target) in existing:
                continue
            variants = sorted({name, *aliases}, key=lambda value: (-len(value), value))
            match = next(((p["no"], variant) for variant in variants if variant for p in valid
                          if variant in "\n".join([p["text"], *p["items"]])), None)
            if match is None:
                continue
            paragraph, evidence = match
            node = nodes.setdefault(target, {
                "id": target, "label": "Concept", "name": name, "aliases": sorted(aliases), "source_articles": [],
            })
            node["source_articles"] = sorted({*node["source_articles"], source})
            edges.append({
                "type": "ABOUT", "src": source, "dst": target, "source_article": source, "source": "rule",
                "role": "main", "paragraph": paragraph, "item": None, "evidence": evidence,
            })
            existing.add((source, target))
            additions += 1
    return additions
