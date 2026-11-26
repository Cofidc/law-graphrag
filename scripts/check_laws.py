# -*- coding: utf-8 -*-
"""自检脚本：检查 data/laws/*.txt 与 data/manifest.json。

检查项：
  1. 文件可按 UTF-8 解码；
  2. 不含替换符 �、全角空格（U+3000）、HTML 标签（<...>）；
  3. 每条的条号从“第一条”开始连续、不重不漏；
  4. 最大条号与 manifest.json 中的 article_count 一致；
  5. 第 1 行是法规全称且与 manifest 的 title 一致。

用法：python scripts/check_laws.py
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAW_DIR = os.path.join(ROOT, "data", "laws")
MANIFEST_PATH = os.path.join(ROOT, "data", "manifest.json")

ARTICLE_RE = re.compile(r"^第([一二三四五六七八九十百零]+)条")
HTML_TAG_RE = re.compile(r"<[^>]*>")

DIGITS = {"零": 0, "一": 1, "二": 2, "三": 3, "四": 4,
          "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
UNITS = {"十": 10, "百": 100, "千": 1000}


def cjk2int(s):
    """中文数字转整数，如 一百零七 -> 107。"""
    total = 0
    section = 0
    num = 0
    for ch in s:
        if ch in DIGITS:
            num = DIGITS[ch]
        elif ch in UNITS:
            unit = UNITS[ch]
            if num == 0:
                section += unit
            else:
                section += num * unit
                num = 0
    return section + num


def check_law(slug, expected_title, expected_count):
    problems = []
    path = os.path.join(LAW_DIR, slug + ".txt")
    if not os.path.exists(path):
        return [("missing", "文件不存在")], 0

    raw = open(path, "rb").read()
    # 1. UTF-8 可解码（无 BOM）。
    if raw.startswith(b"\xef\xbb\xbf"):
        problems.append(("bom", "存在 UTF-8 BOM"))
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        problems.append(("decode", "UTF-8 解码失败: %s" % exc))
        return problems, 0

    # 2. 非法字符 / HTML 标签。
    if "\ufffd" in text:
        problems.append(("replacement", "含替换符 �"))
    if "\u3000" in text:
        problems.append(("fullwidth-space", "含全角空格 U+3000"))
    if HTML_TAG_RE.search(text):
        problems.append(("html", "含 HTML 标签"))

    lines = [ln for ln in text.split("\n") if ln.strip()]

    # 5. 第 1 行标题。
    if lines:
        if lines[0].strip() != expected_title:
            problems.append(("title", "首行标题不符: %r" % lines[0][:40]))
    else:
        problems.append(("empty", "文件为空"))

    # 3/4. 条号连续。
    nums = []
    for ln in lines:
        m = ARTICLE_RE.match(ln.strip())
        if m:
            nums.append(cjk2int(m.group(1)))
    count = len(nums)
    expected = list(range(1, count + 1))
    if nums != expected:
        problems.append(("sequence", "条号不连续或重复: %s" % _fmt_seq(nums, count)))
    if expected_count is not None and count != expected_count:
        problems.append(("count", "条数 %d 与 manifest 的 %d 不一致" % (count, expected_count)))

    return problems, count


def _fmt_seq(nums, count):
    expected = list(range(1, count + 1))
    if len(nums) != len(expected):
        return "共 %d 条" % len(nums)
    for a, b in zip(nums, expected):
        if a != b:
            return "第 %d 个条号应为 %d，实际 %d" % (expected.index(b) + 1, b, a)
    return "未知问题"


def main():
    with open(MANIFEST_PATH, encoding="utf-8") as f:
        manifest = json.load(f)

    all_ok = True
    print("=" * 72)
    for entry in manifest:
        slug = entry["slug"]
        if entry.get("status") == "missing":
            print("[missing] %-12s 跳过（%s）" % (slug, entry.get("note", "")))
            continue
        problems, count = check_law(slug, entry["title"], entry.get("article_count"))
        if problems:
            all_ok = False
            status = "FAIL"
        else:
            status = "OK"
        print("[%s] %-12s %-3d 条  %s" % (status, slug, count, entry["title"]))
        for kind, msg in problems:
            print("        - [%s] %s" % (kind, msg))
    print("=" * 72)
    print("全部通过" if all_ok else "存在未通过项，请检查上面的 FAIL 项")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
