import argparse
import logging

import jieba
import numpy as np
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi

from .corpus import index_text, read_jsonl
from .embeddings import BgeM3, article_embeddings
from .graph import DATA, ROOT, citation_neighbors
from .reranker import BgeReranker

jieba.setLogLevel(logging.WARNING)
RERANK_MODES = ("hybrid_rerank", "hybrid_expand_rerank")
EXPAND_MODES = ("hybrid_expand", "hybrid_expand_rerank")
MODES = ("hybrid", "hybrid_expand", *RERANK_MODES)


def tokenize(text):
    return [
        token for token in jieba.lcut(text.casefold())
        if any(char.isalnum() for char in token)
    ]


def ranked(results):
    return sorted(results, key=lambda result: (-result["score"], result["id"]))


def rrf(bm25_ids, vector_ids, k=60):
    fused = {}
    for source, article_ids in (("bm25", bm25_ids), ("vector", vector_ids)):
        for rank, article_id in enumerate(article_ids, start=1):
            result = fused.setdefault(article_id, {"id": article_id, "score": 0.0, "sources": []})
            result["score"] += 1 / (k + rank)
            result["sources"].append(source)
    return ranked(fused.values())


def merge_expansion(results, neighbors, eligible_ids, decay=0.5):
    seeds = {result["id"]: result["score"] for result in results[:5]}
    merged = {result["id"]: result for result in results}
    for neighbor in neighbors:
        article_id = neighbor["id"]
        if article_id not in eligible_ids:
            continue
        score = seeds[neighbor["seed_id"]] * decay
        current = merged.get(article_id)
        if current is not None and score <= current["score"]:
            continue
        merged[article_id] = {
            "id": article_id,
            "score": score,
            "sources": ["expand"],
            "expansion": {"seed_id": neighbor["seed_id"], "edge": neighbor["edge"]},
        }
    return ranked(merged.values())


def merge_candidate_pool(results, neighbors, eligible_ids):
    merged = {result["id"]: dict(result) for result in results}
    for neighbor in neighbors:
        article_id = neighbor["id"]
        if article_id not in eligible_ids:
            continue
        candidate = merged.setdefault(article_id, {"id": article_id, "sources": []})
        if "expansions" not in candidate:
            candidate["sources"] = [*candidate["sources"], "expand"]
            candidate["expansions"] = []
        candidate["expansions"].append({"seed_id": neighbor["seed_id"], "edge": neighbor["edge"]})
    return list(merged.values())


def add_search_options(parser):
    parser.add_argument("-k", type=int, default=10, help="证据条数")
    parser.add_argument("--rrf-k", type=int, default=60)
    parser.add_argument("--decay", type=float, default=0.5, help="一跳扩展衰减系数")
    parser.add_argument("--pool", type=int, default=30, help="重排前的 RRF 候选数")
    parser.add_argument("--seeds", type=int, default=5, help="图扩展重排的种子数")


def validate_search_options(parser, args):
    if args.k < 1 or args.rrf_k < 1 or not 0 <= args.decay <= 1:
        parser.error("-k 和 --rrf-k 必须为正整数，--decay 必须在 [0, 1] 内。")
    if args.pool < 1 or args.seeds < 0:
        parser.error("--pool 必须为正整数，--seeds 必须为非负整数。")


class SearchEngine:
    def __init__(self, rerank=False):
        load_dotenv(ROOT / ".env")
        documents = {}
        self.cites = {}
        for article in read_jsonl(DATA / "articles.jsonl"):
            content = index_text(article)
            if content is not None:
                documents[article["id"]] = content
                self.cites[article["id"]] = article["cite"]
        self.ids = list(documents)
        self.documents = documents
        self.bm25 = BM25Okapi([tokenize(content) for content in documents.values()])
        self.encoder = BgeM3()
        self.vectors = article_embeddings(self.encoder, documents, DATA / "cache")
        self.reranker = BgeReranker() if rerank else None

    def hybrid(self, question, rrf_k=60):
        terms = tokenize(question)
        bm25_scores = self.bm25.get_scores(terms)
        hits = [
            index for index, frequencies in enumerate(self.bm25.doc_freqs)
            if any(term in frequencies for term in terms)
        ]
        bm25_ids = [
            self.ids[index]
            for index in sorted(hits, key=lambda index: (-bm25_scores[index], self.ids[index]))
        ]
        vector_scores = self.vectors @ self.encoder.encode([question])[0]
        vector_ids = [
            self.ids[index]
            for index in sorted(
                range(len(self.ids)), key=lambda index: (-vector_scores[index], self.ids[index])
            )
        ]
        return rrf(bm25_ids, vector_ids, rrf_k)

    def expand(self, results, driver, decay=0.5):
        seeds = [result["id"] for result in results[:5]]
        return merge_expansion(results, citation_neighbors(driver, seeds), self.cites, decay)

    def rerank(self, question, results, pool=30, driver=None, seeds=5):
        candidates = results[:pool]
        if driver is not None and seeds:
            seed_ids = [result["id"] for result in results[:seeds]]
            candidates = merge_candidate_pool(
                candidates, citation_neighbors(driver, seed_ids), self.documents
            )
        # index_text already starts with the citation and excludes invalid paragraphs.
        passages = [self.documents[candidate["id"]] for candidate in candidates]
        scores = self.reranker.score(question, passages)
        return ranked(
            {**candidate, "score": score}
            for candidate, score in zip(candidates, scores, strict=True)
        ), candidates

    def rank_candidates(self, question, results, mode, driver, decay, pool, seeds):
        if mode in RERANK_MODES:
            return self.rerank(
                question, results, pool, driver if mode == "hybrid_expand_rerank" else None, seeds
            )
        if mode == "hybrid_expand":
            results = self.expand(results, driver, decay)
        return results, results

    def top_k(self, results, k):
        return [{**result, "cite": self.cites[result["id"]]} for result in results[:k]]
