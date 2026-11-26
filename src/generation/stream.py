"""在线流式生成（阶段 5 设计 5.1～5.3）：逐句核对后推送，规则与 answer.generate_answer 完全一致。

generate_answer 是离线评测用的（先拿全文再按时间线重放），不改动；本模块复用 render_prompt、
SentenceBuffer、check_sentence、refusal_text、answer_kind，由 tests/test_app.py 保证两者的
final_text、answer_kind、regenerated、failed 一致。
"""
import time

from .answer import answer_kind, refusal_text, render_prompt
from .citations import (ARTICLE_ID, BRACKET, LAW_ARTICLE, NUMBERS, SentenceBuffer, bracket_numbers,
                        check_sentence)


def sentence_citations(text, corpus, numbering):
    """句中引用及其位置：[{n, id, start, end}]。

    start/end 是整个括号（如“[2、5]”）在 text 中的位置；一个括号含多个序号时每个序号各一项、共用位置。
    短序号按 numbering 映射为证据 id（与 citations.extract_citations 同一解析）；完整编号和
    “《简称》第X条”写法只在指向证据内法条时给出，n 为其证据序号。
    """
    numbering = list(numbering or ())
    position = {article_id: index for index, article_id in enumerate(numbering, 1)}
    found = []
    for match in BRACKET.finditer(text):
        content = match.group(1)
        if NUMBERS.match(content):
            for number in bracket_numbers(content):
                if 1 <= number <= len(numbering):
                    found.append({"n": number, "id": numbering[number - 1],
                                  "start": match.start(), "end": match.end()})
            continue
        for article_id in ARTICLE_ID.findall(content):
            if article_id in position:
                found.append({"n": position[article_id], "id": article_id,
                              "start": match.start(), "end": match.end()})
    for match in LAW_ARTICLE.finditer(text):
        article_id = corpus.resolve(match.group(1), match.group(2))
        if article_id in position:
            found.append({"n": position[article_id], "id": article_id, "start": match.start(), "end": match.end()})
    found.sort(key=lambda c: (c["start"], c["n"]))
    if found:
        # Offsets match JavaScript String.slice, including after non-BMP characters.
        offsets, end = [0], 0
        for char in text:
            end += 1 if ord(char) <= 0xFFFF else 2
            offsets.append(end)
        for citation in found:
            citation["start"] = offsets[citation["start"]]
            citation["end"] = offsets[citation["end"]]
    return found


def _checked(chunks, allowed, corpus, numbering, out):
    """逐句核对一次生成；通过的句子 yield 出去。结果写入 out：ok、text、failed。"""
    buffer, parts = SentenceBuffer(), []
    try:
        for chunk, _ in chunks:
            parts.append(chunk)
            for sentence in buffer.feed(chunk):
                check = check_sentence(sentence, allowed, corpus, numbering)
                if not check.ok:
                    out.update(ok=False, failed=check, text="".join(parts))
                    return
                yield sentence
        for sentence in buffer.flush():
            check = check_sentence(sentence, allowed, corpus, numbering)
            if not check.ok:
                out.update(ok=False, failed=check, text="".join(parts))
                return
            yield sentence
        out.update(ok=True, failed=None, text="".join(parts))
    finally:
        close = getattr(chunks, "close", None)
        if close is not None:
            close()


def stream_answer(question, intents, evidence_ids, corpus, client, *, relation_lines=None, stage="answer",
                  numbered=True, speed=1.0, cancel=None, started=None, clock=time.perf_counter):
    """同步生成器，产出 (事件名, 数据)：sentence / reset / done。

    client 需要提供 stream(stage, messages, speed=, cancel=, info=)。started 为计时起点
    （默认调用时刻；服务端传入收到问题的时刻，使首句延迟与论文 R2 口径一致：检索 + 首句）。
    cancel 置位后不再产出任何事件（也不产出 done）。
    """
    started = clock() if started is None else started
    allowed = set(evidence_ids)
    numbering = list(evidence_ids) if numbered else None
    state = {"first": None, "hit": True}

    def cancelled():
        return cancel is not None and cancel.is_set()

    def sentence_event(text):
        if state["first"] is None:
            state["first"] = round(clock() - started, 4)
        return "sentence", {"text": text, "citations": sentence_citations(text, corpus, numbering)}

    def attempt(stage_name, prompt, out):
        info = {}
        chunks = client.stream(stage_name, [{"role": "user", "content": prompt}], speed=speed, cancel=cancel,
                               info=info)
        for sentence in _checked(chunks, allowed, corpus, numbering, out):
            if cancelled():
                return
            yield sentence_event(sentence)
        state["hit"] = state["hit"] and info.get("hit", False)

    prompt = render_prompt(question, intents, evidence_ids, corpus, relation_lines, numbered=numbered)
    first = {}
    yield from attempt(stage, prompt, first)
    if cancelled() or not first:
        return
    regenerated = failed = False
    if first["ok"]:
        final_text = first["text"]
    else:
        regenerated = True
        invalid = [c.raw for c in first["failed"].invalid]
        yield "reset", {"reason": "citation_check_failed", "invalid": invalid}
        prompt2 = render_prompt(question, intents, evidence_ids, corpus, relation_lines,
                                allowed_retry=list(evidence_ids), invalid=invalid, numbered=numbered)
        second = {}
        yield from attempt(stage + "_retry", prompt2, second)
        if cancelled() or not second:
            return
        if second["ok"]:
            final_text = second["text"]
        else:
            failed = True
            final_text = refusal_text(evidence_ids, corpus, "这个问题（生成的回答未通过引用核对）")
            # 第二次也未通过：清掉第二次已推送的句子，再推送一条依据不足说明，使显示内容等于 final_text。
            yield "reset", {"reason": "retry_failed", "invalid": [c.raw for c in second["failed"].invalid]}
            yield sentence_event(final_text)
    total = round(clock() - started, 4)
    yield "done", {"kind": answer_kind(final_text), "final_text": final_text, "regenerated": regenerated,
                   "failed": failed, "first_sentence_seconds": state["first"] if state["first"] is not None else total,
                   "total_seconds": total, "cache_hit": state["hit"], "history_id": None}
