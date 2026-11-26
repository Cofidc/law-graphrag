"""引用解析与按句核对（设计 6.1）。在线流式与离线实验共用本模块。"""
import re
from dataclasses import dataclass, field

SENTENCE_ENDS = "。！？；\n"
BRACKET = re.compile(r"[\[【]([^\[\]【】]{1,120})[\]】]")
ARTICLE_ID = re.compile(r"[a-z][a-z0-9_]*:\d+")
LAW_ARTICLE = re.compile(r"《([^《》]{1,60})》\s*第([零〇一二两三四五六七八九十百千\d]+)条")
# 短序号（设计 v0.2）：[3]、[2][5]、[2,5]、[2、5]、[2-4]
NUMBERS = re.compile(r"^\s*\d{1,3}(?:\s*(?:[,，、;；]|[-–—～~至])\s*\d{1,3})*\s*$")
NUMBER_TOKEN = re.compile(r"\d{1,3}|[-–—～~至]")


@dataclass
class Citation:
    raw: str
    article_id: str | None  # None 表示无法映射到语料中的法条
    form: str  # "number"（短序号）、"bracket"（完整编号）或 "law"（“《简称》第X条”）


@dataclass
class SentenceCheck:
    sentence: str
    citations: list = field(default_factory=list)
    invalid: list = field(default_factory=list)

    @property
    def ok(self):
        return not self.invalid


def bracket_numbers(content):
    """“2、5”→[2, 5]；“2-4”→[2, 3, 4]。"""
    tokens, numbers = NUMBER_TOKEN.findall(content), []
    index = 0
    while index < len(tokens):
        if index + 2 < len(tokens) and not tokens[index + 1].isdigit():
            start, end = int(tokens[index]), int(tokens[index + 2])
            numbers.extend(range(start, end + 1) if start <= end else (start, end))
            index += 3
        else:
            numbers.append(int(tokens[index]))
            index += 1
    return numbers


def extract_citations(text, corpus, numbering=None):
    """numbering 为证据 id 列表时，[n] 映射为第 n 条证据；越界序号的 article_id 为 None。"""
    found = []
    for match in BRACKET.finditer(text):
        if numbering is not None and NUMBERS.match(match.group(1)):
            for number in bracket_numbers(match.group(1)):
                article_id = numbering[number - 1] if 1 <= number <= len(numbering) else None
                found.append(Citation(f"[{number}]", article_id, "number"))
            continue
        for article_id in ARTICLE_ID.findall(match.group(1)):
            found.append(Citation(article_id, article_id if article_id in corpus.articles else None, "bracket"))
    for match in LAW_ARTICLE.finditer(text):
        found.append(Citation(match.group(0), corpus.resolve(match.group(1), match.group(2)), "law"))
    return found


def check_sentence(sentence, allowed, corpus, numbering=None):
    citations = extract_citations(sentence, corpus, numbering)
    invalid = [c for c in citations
               if c.article_id is None or c.article_id not in allowed or not corpus.citable(c.article_id)]
    return SentenceCheck(sentence, citations, invalid)


def split_sentences(text):
    sentences, start = [], 0
    for index, char in enumerate(text):
        if char in SENTENCE_ENDS:
            if text[start:index + 1].strip():
                sentences.append(text[start:index + 1])
            start = index + 1
    if text[start:].strip():
        sentences.append(text[start:])
    return sentences


class SentenceBuffer:
    """流式按句缓冲：feed 返回本次凑满的完整句子，flush 返回剩余部分。"""

    def __init__(self):
        self.buffer = ""

    def feed(self, chunk):
        self.buffer += chunk
        cut = max((self.buffer.rfind(char) for char in SENTENCE_ENDS), default=-1)
        if cut < 0:
            return []
        complete, self.buffer = self.buffer[:cut + 1], self.buffer[cut + 1:]
        return split_sentences(complete)

    def flush(self):
        rest, self.buffer = self.buffer, ""
        return split_sentences(rest)


def cited_ids(text, corpus, numbering=None):
    """回答中出现的全部引用，映射为法条 id（去重、保序）；无法映射的保留原文。"""
    out = []
    for citation in extract_citations(text, corpus, numbering):
        key = citation.article_id or f"?{citation.raw}"
        if key not in out:
            out.append(key)
    return out
