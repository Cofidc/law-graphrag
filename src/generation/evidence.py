"""证据组织：法条有效原文、法规名称到 id 的映射、证据内部的图关系摘要（设计第 3、4 节）。"""
import re
from collections import defaultdict

from src.retrieval.corpus import read_jsonl
from src.retrieval.graph import DATA

DIGITS = {"零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
UNITS = {"十": 10, "百": 100, "千": 1000}
RELATION_LABELS = {"CITES": "引用", "ELABORATES": "细化", "SANCTIONS": "罚则对应", "SUPERSEDES": "新法取代"}
SHARED_LABELS = ("Situation", "Consequence", "Concept")
SHARED_EDGES = {"APPLIES_WHEN": "Situation", "PROVIDES": "Consequence", "ABOUT": "Concept"}
MAX_DEGREE = 20
MAX_LINES = 10
PER_PAIR = 2


def chinese_number(text):
    """“三十九”“一百零二”“39”→ 整数；无法解析返回 None。"""
    if text.isdigit():
        return int(text)
    total, current = 0, 0
    for char in text:
        if char in DIGITS:
            current = DIGITS[char]
        elif char in UNITS:
            total += (current or 1) * UNITS[char]
            current = 0
        else:
            return None
    return total + current


def normalize_law(name):
    name = re.sub(r"[\s（）()〔〕]", "", name)
    return name.removeprefix("中华人民共和国")


class Corpus:
    def __init__(self, data=DATA):
        self.data = data
        self.articles = {row["id"]: row for row in read_jsonl(data / "articles.jsonl")}
        self.law_slugs = {}
        for article in self.articles.values():
            for name in (article["law"], article["law_short"]):
                self.law_slugs[normalize_law(name)] = article["slug"]

    def cite(self, article_id):
        return self.articles[article_id]["cite"]

    def valid_text(self, article_id):
        article = self.articles[article_id]
        lines = [line for paragraph in article["paragraphs"] if paragraph["status"] == "valid"
                 for line in (paragraph["text"], *paragraph["items"])]
        return "\n".join(lines)

    def citable(self, article_id):
        """存在且不是整条失效。"""
        article = self.articles.get(article_id)
        return article is not None and article["status"] != "repealed" and bool(self.valid_text(article_id))

    def resolve(self, law_name, number_text):
        slug = self.law_slugs.get(normalize_law(law_name))
        number = chinese_number(number_text)
        if slug is None or number is None:
            return None
        article_id = f"{slug}:{number}"
        return article_id if article_id in self.articles else None

    def evidence_block(self, ids, numbered=False):
        """numbered=True 时用 [1]～[n] 标注（设计 v0.2），否则用完整编号。"""
        return "\n\n".join(
            f"[{index if numbered else article_id}] {self.cite(article_id)}\n{self.valid_text(article_id)}"
            for index, article_id in enumerate(ids, 1))


class RelationGraph:
    def __init__(self, corpus, data=None):
        data = corpus.data if data is None else data
        self.corpus = corpus
        nodes = {row["id"]: row for row in read_jsonl(data / "kg" / "nodes.jsonl")}
        refs = [{**edge, "type": "CITES"} for edge in read_jsonl(data / "edges_refs.jsonl") if edge["resolved"]]
        self.relations = []
        self.members = defaultdict(set)
        self.node_names = {}
        for edge in refs + read_jsonl(data / "kg" / "edges.jsonl"):
            kind = edge["type"]
            if kind in RELATION_LABELS:
                self.relations.append((edge["src"], edge["dst"], kind))
            elif kind in SHARED_EDGES and nodes.get(edge["dst"], {}).get("label") == SHARED_EDGES[kind]:
                if edge["src"] in corpus.articles:
                    self.members[edge["dst"]].add(edge["src"])
                    self.node_names[edge["dst"]] = nodes[edge["dst"]]["name"]
        self.by_article = defaultdict(set)
        for node, articles in self.members.items():
            for article_id in articles:
                self.by_article[article_id].add(node)

    def name(self, article_id, order=None):
        if order is not None:
            return f"[{order[article_id] + 1}]{self.corpus.cite(article_id)}"
        return f"{self.corpus.cite(article_id)}[{article_id}]"

    def summary_lines(self, ids, max_lines=MAX_LINES, per_pair=PER_PAIR, max_degree=MAX_DEGREE, numbered=False):
        """证据内部的关系：先法条间关系（按证据顺序），再共享中间节点（每对最多 per_pair 个，度数小者优先）。"""
        order = {article_id: index for index, article_id in enumerate(ids)}
        label = order if numbered else None
        lines, seen = [], set()
        for src, dst, kind in sorted((r for r in self.relations if r[0] in order and r[1] in order and r[0] != r[1]),
                                     key=lambda r: (order[r[0]], order[r[1]], r[2])):
            if (src, dst, kind) in seen:
                continue
            seen.add((src, dst, kind))
            lines.append(f"{self.name(src, label)} ——（{RELATION_LABELS[kind]}）→ {self.name(dst, label)}")
        for i, first in enumerate(ids):
            for second in ids[i + 1:]:
                shared = [node for node in self.by_article[first] & self.by_article[second]
                          if len(self.members[node]) <= max_degree]
                shared.sort(key=lambda node: (len(self.members[node]), node))
                for node in shared[:per_pair]:
                    lines.append(f"{self.name(first, label)} 与 {self.name(second, label)} 都涉及：{self.node_names[node]}")
        return lines[:max_lines]
