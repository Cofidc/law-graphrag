import argparse
import logging

import jieba
import numpy as np
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi

from .corpus import index_text, read_jsonl
from .embeddings import BgeM3, article_embeddings
from .graph import DATA, ROOT, citation_neighbors

jieba.setLogLevel(logging.WARNING)
MODES = ("hybrid", "hybrid_expand")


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


def add_search_options(parser):
    parser.add_argument("-k", type=int, default=10, help="证据条数")
    parser.add_argument("--rrf-k", type=int, default=60)
    parser.add_argument("--decay", type=float, default=0.5, help="一跳扩展衰减系数")


def validate_search_options(parser, args):
    if args.k < 1 or args.rrf_k < 1 or not 0 <= args.decay <= 1:
        parser.error("-k 和 --rrf-k 必须为正整数，--decay 必须在 [0, 1] 内。")


class SearchEngine:
    def __init__(self):
        load_dotenv(ROOT / ".env")
        documents = {}
        self.cites = {}
        for article in read_jsonl(DATA / "articles.jsonl"):
            content = index_text(article)
            if content is not None:
                documents[article["id"]] = content
                self.cites[article["id"]] = article["cite"]
        self.ids = list(documents)
        self.bm25 = BM25Okapi([tokenize(content) for content in documents.values()])
        self.encoder = BgeM3()
        self.vectors = article_embeddings(self.encoder, documents, DATA / "cache")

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

    def top_k(self, results, k):
        return [{**result, "cite": self.cites[result["id"]]} for result in results[:k]]
