from concurrent.futures import ThreadPoolExecutor
from math import isfinite

from src.kg.api import prompt
from src.kg.extraction import evidence_error, valid_text
from src.retrieval.corpus import index_text
from src.retrieval.embeddings import article_embeddings

LOWER_LAWS = {"ldhtf_ssl", "jieshi1", "jieshi2", "gsbxtl"}
TOP_K = 5
MIN_CONFIDENCE = 0.7


def candidate_pairs(articles, selected, references, encoder, cache_dir):
    documents = {
        article["id"]: content
        for article in articles if (content := index_text(article)) is not None
    }
    indexed = {article["id"]: article for article in articles}
    positions = {key: index for index, key in enumerate(documents)}
    citations = {
        frozenset((ref["src"], ref["dst"])) for ref in references if ref["resolved"]
    }
    vectors = article_embeddings(encoder, documents, cache_dir)
    for source in selected:
        src = source["id"]
        if source["slug"] not in LOWER_LAWS or src not in positions:
            continue
        scores = vectors @ vectors[positions[src]]
        eligible = [
            dst for dst in documents
            if indexed[dst]["slug"] != source["slug"]
            and (source["slug"] != "gsbxtl" or indexed[dst]["slug"] == "shbxf")
            and frozenset((src, dst)) not in citations
        ]
        eligible.sort(key=lambda dst: (-scores[positions[dst]], dst))
        for rank, dst in enumerate(eligible[:TOP_K], 1):
            yield source, indexed[dst], rank, float(scores[positions[dst]])


def judge_pairs(pairs, api):
    def judge(pair):
        source, target, rank, similarity = pair
        src, dst = source["id"], target["id"]
        key = f"{src}--{dst}"
        content = prompt(
            "elaborates", src_cite=source["cite"], dst_cite=target["cite"],
            src_text=valid_text(source), dst_text=valid_text(target),
        )
        call = api.call("elaborates", key, content)
        value = call["value"]
        verdict = {
            "src": src, "dst": dst, "rank": rank, "similarity": round(similarity, 6), "accepted": False,
        }
        reason = call.get("failure")
        if value is not None:
            decision, explanation, confidence = (value.get(k) for k in ("decision", "reason", "confidence"))
            verdict.update({k: value.get(k) for k in ("decision", "reason", "confidence", "evidence", "paragraph", "item")})
            if (decision not in ("yes", "no") or not isinstance(explanation, str) or not explanation.strip()
                    or type(confidence) not in (float, int) or not isfinite(confidence) or not 0 <= confidence <= 1):
                reason = "invalid_verdict"
            elif decision == "no":
                reason = "model_no"
            elif confidence < MIN_CONFIDENCE:
                reason = "low_confidence"
            elif target["slug"] in LOWER_LAWS:
                reason = "not_upper_law"
            else:
                reason = evidence_error(source, value)
        verdict["accepted"] = reason is None
        verdict["outcome"] = "accepted" if reason is None else reason
        return verdict, ("elaborates", key, call)

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(judge, pairs))
    return [result[0] for result in results], [result[1] for result in results]


def elaboration_edges(verdicts):
    return [{
        "type": "ELABORATES", "src": row["src"], "dst": row["dst"], "source_article": row["src"],
        **{key: row[key] for key in ("reason", "confidence", "paragraph", "item", "evidence")},
    } for row in verdicts if row["accepted"]]

