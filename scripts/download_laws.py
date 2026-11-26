# -*- coding: utf-8 -*-
"""下载并清洗 8 部劳动争议相关法规原文。

数据来源（优先级第 1）：国家法律法规数据库 flk.npc.gov.cn
  - 标题检索  POST https://flk.npc.gov.cn/law-search/search/list
      body: {"searchRange":1,"sxrq":[],"gbrq":[],"searchType":1,"sxx":[],
             "gbrqYear":[],"flfgCodeId":[],"zdjgCodeId":[],"searchContent":"..."}
      searchType=1 表示按标题检索。
  - 详情      GET  https://flk.npc.gov.cn/law-search/search/flfgDetails?bbbs=...
      返回 title / gbrq(公布日期) / sxrq(施行日期) / flxz / zdjgName / ossFile 等。
  - 下载链接  GET  https://flk.npc.gov.cn/law-search/download/pc?format=docx&bbbs=...
      返回 {"data":{"url": 带签名的公开 OSS 链接, "urlIn": 内网链接}}。
  - 下载 docx 后，用 python-docx 抽取段落并清洗。

清洗规则（详见 data/README.md）：
  第 1 行为法规全称；保留编/章/节标题行、第X条及其下各款/各项；
  删除目录、题注（通过/修正历史说明）、司法解释的文号行、全角空格；
  条号与正文之间用半角空格分隔。

用法：python scripts/download_laws.py
"""

import json
import os
import re
import sys
import time

import requests
import docx

BASE = "https://flk.npc.gov.cn"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Referer": BASE + "/",
}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(ROOT, "data", "raw")
LAW_DIR = os.path.join(ROOT, "data", "laws")
MANIFEST_PATH = os.path.join(ROOT, "data", "manifest.json")

DOWNLOADED_AT = "2026-11-25"

# 每部法规的元数据。bbbs 为 flk.npc.gov.cn 内部文档号（已核实为现行有效的最新版本）。
LAWS = [
    {
        "slug": "ldhtf",
        "title": "中华人民共和国劳动合同法",
        "bbbs": "2c909fdd678bf17901678bf74d7106b3",
        "doc_no": "主席令第六十五号",
        "version": "2012年修正",
        "effective_date": "2013-07-01",
    },
    {
        "slug": "ldf",
        "title": "中华人民共和国劳动法",
        "bbbs": "ff8080816f135f46016f20f16ee11737",
        "doc_no": "主席令第二十八号",
        "version": "2018年修正",
        "effective_date": "2018-12-29",
    },
    {
        "slug": "ldhtf_ssl",
        "title": "中华人民共和国劳动合同法实施条例",
        "bbbs": "ff8080816f3cbb3c016f40927caf049c",
        "doc_no": "国务院令第535号",
        "version": "2008年公布",
        "effective_date": "2008-09-18",
    },
    {
        "slug": "ldzytjzcf",
        "title": "中华人民共和国劳动争议调解仲裁法",
        "bbbs": "2c909fdd678bf17901678bf64f28039d",
        "doc_no": "主席令第八十号",
        "version": "2007年通过",
        "effective_date": "2008-05-01",
    },
    {
        "slug": "jieshi1",
        "title": "最高人民法院关于审理劳动争议案件适用法律问题的解释（一）",
        "bbbs": "ff80808177e75f88017800739d621b12",
        "doc_no": "法释〔2020〕26号",
        "version": "2020年制定",
        "effective_date": "2021-01-01",
    },
    {
        "slug": "jieshi2",
        "title": "最高人民法院关于审理劳动争议案件适用法律问题的解释（二）",
        "bbbs": "ff80818198a7eafa0199329bcc11687f",
        "doc_no": "法释〔2025〕12号",
        "version": "2025年制定",
        "effective_date": "2025-09-01",
    },
    {
        "slug": "shbxf",
        "title": "中华人民共和国社会保险法",
        "bbbs": "ff8080816f135f46016f210989b9179a",
        "doc_no": "主席令第三十五号",
        "version": "2018年修正",
        "effective_date": "2018-12-29",
    },
    {
        "slug": "gsbxtl",
        "title": "工伤保险条例",
        "bbbs": "ff8080816f3cbb3c016f40d5bc0f0659",
        "doc_no": "国务院令第375号",
        "version": "2010年修订",
        "effective_date": "2011-01-01",
    },
]


def http_get_json(url, **kwargs):
    for attempt in range(4):
        try:
            r = requests.get(url, headers=HEADERS, timeout=60, **kwargs)
            r.raise_for_status()
            return r.json()
        except Exception as exc:  # noqa: BLE001
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))


def fetch_download_url(bbbs):
    """取 docx 的带签名公开下载链接。"""
    url = BASE + "/law-search/download/pc"
    data = http_get_json(url, params={"format": "docx", "bbbs": bbbs})
    if data.get("code") != 200 or not data.get("data"):
        raise RuntimeError("download/pc 失败: %s" % data)
    return data["data"]["url"]


def download_raw(law):
    """下载 docx 到 data/raw/<slug>.docx（已存在则不重复下载）。"""
    os.makedirs(RAW_DIR, exist_ok=True)
    path = os.path.join(RAW_DIR, law["slug"] + ".docx")
    if os.path.exists(path) and os.path.getsize(path) > 0:
        print("[raw] 已存在 %s" % path)
        return path
    dl_url = fetch_download_url(law["bbbs"])
    for attempt in range(4):
        try:
            r = requests.get(dl_url, headers={"User-Agent": HEADERS["User-Agent"]}, timeout=120)
            r.raise_for_status()
            with open(path, "wb") as f:
                f.write(r.content)
            print("[raw] 已下载 %s (%d bytes)" % (path, len(r.content)))
            return path
        except Exception as exc:  # noqa: BLE001
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))


# ---------------------------------------------------------------- 清洗 ----

ARTICLE_RE = re.compile(r"^第[一二三四五六七八九十百零]+条")
HEADING_RE = re.compile(r"^第[一二三四五六七八九十]+[章节编]")
DOCNO_RE = re.compile(r"^法释〔\d{4}〕\d+号$")


def norm(s):
    """删除全角空格，折叠连续半角空格，去掉首尾空白。"""
    s = s.replace("\u3000", "")
    s = re.sub(r"[ \t]+", " ", s)
    return s.strip()


def prefix_with_space(text):
    """给“第X条/第X章/第X节”与后文之间补一个半角空格。"""
    m = re.match(r"^(第[一二三四五六七八九十百零]+条|第[一二三四五六七八九十]+[章节编])(.*)$", text)
    if not m:
        return text
    head, rest = m.group(1), m.group(2)
    rest = rest.strip()
    return (head + " " + rest).strip() if rest else head


def clean_docx(path):
    d = docx.Document(path)
    items = [p.text for p in d.paragraphs if p.text.strip()]
    norms = [norm(t) for t in items]

    # 1) 标题：直到出现 文号行 / 题注（以括号开头）/ 目录 为止。
    title_end = len(items)
    for i, n in enumerate(norms):
        if DOCNO_RE.match(n) or n.startswith(("（", "(")) or n == "目录":
            title_end = i
            break
    title = "".join(items[:title_end]).replace("\n", "").replace("\u3000", "")
    title = re.sub(r"\s+", "", title)

    # 2) 正文起点。
    first_article = next((i for i, n in enumerate(norms) if ARTICLE_RE.match(n)), None)
    if first_article is None:
        raise RuntimeError("未找到第一条：%s" % path)

    heading_idx = [i for i, n in enumerate(norms) if HEADING_RE.match(n) and not ARTICLE_RE.match(n)]
    body_start = None
    if heading_idx:
        before = [i for i in heading_idx if i < first_article]
        if before:
            body_start = max(before)  # 有编/章/节结构的法规：从正文第一章开始
            content_items = items[body_start:]
        else:
            body_start = None
            content_items = None
    else:
        body_start = None
        content_items = None

    lines = [title]

    if content_items is None:
        # 无编/章/节结构（司法解释）：文号行与题注块只出现在第一条之前，
        # 仅在该范围内跳过；第一条之后（含引言之后的各项）全部保留。
        skipping_note = False
        for i in range(title_end, len(items)):
            n = norms[i]
            if i < first_article:
                if DOCNO_RE.match(n):
                    continue
                if not skipping_note and n.startswith(("（", "(")):
                    skipping_note = True
                if skipping_note:
                    if "）" in n or ")" in n:
                        skipping_note = False
                    continue
            lines.append(prefix_with_space(n))
    else:
        for t in content_items:
            lines.append(prefix_with_space(norm(t)))

    # 去空行（章与条之间不留空行）。
    lines = [ln for ln in lines if ln.strip()]
    return lines


def article_count(lines):
    return sum(1 for ln in lines if ARTICLE_RE.match(ln))


def write_txt(slug, lines):
    os.makedirs(LAW_DIR, exist_ok=True)
    path = os.path.join(LAW_DIR, slug + ".txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return path


def build_manifest():
    manifest = []
    for law in LAWS:
        txt_path = os.path.join(LAW_DIR, law["slug"] + ".txt")
        with open(txt_path, encoding="utf-8") as f:
            lines = f.read().split("\n")
        count = article_count(lines)
        manifest.append({
            "slug": law["slug"],
            "title": law["title"],
            "doc_no": law["doc_no"],
            "version": law["version"],
            "effective_date": law["effective_date"],
            "source_url": BASE + "/detail?title=" + requests.utils.quote(law["title"]) + "&id=" + law["bbbs"],
            "downloaded_at": DOWNLOADED_AT,
            "article_count": count,
            "status": "ok",
        })
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    return manifest


def main():
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(LAW_DIR, exist_ok=True)

    for law in LAWS:
        print("== %s %s ==" % (law["slug"], law["title"]))
        raw_path = download_raw(law)
        # 用详情接口校验文档号与标题一致，避免误下旧版本。
        detail = http_get_json(BASE + "/law-search/search/flfgDetails", params={"bbbs": law["bbbs"]})
        d = detail.get("data") or {}
        if d.get("title") != law["title"]:
            print("  [警告] 标题不一致：期望 %s，实际 %s" % (law["title"], d.get("title")))
        lines = clean_docx(raw_path)
        assert lines[0].replace(" ", "") == law["title"].replace(" ", ""), \
            "首行标题不匹配: %r vs %r" % (lines[0], law["title"])
        out = write_txt(law["slug"], lines)
        print("  -> %s  条数=%d" % (out, article_count(lines)))

    manifest = build_manifest()
    print("\nmanifest.json 已生成：%d 部法规" % len(manifest))
    for m in manifest:
        print("  %-10s %-3d 条  %s" % (m["slug"], m["article_count"], m["status"]))


if __name__ == "__main__":
    sys.exit(main())
