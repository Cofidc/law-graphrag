"""生成 + 按句引用核对 + 重生成一次 + 依据不足兜底（设计第 3 节、6.1）。

在线与离线共用 run_checked()：输入是 (文本分片, 到达秒数) 的时间线。在线服务把流式分片直接传入；
离线实验传入缓存里记录的时间线，两者经过同一段核对代码。
"""
from pathlib import Path
from string import Template

from .citations import SentenceBuffer, check_sentence, cited_ids, extract_citations, split_sentences

PROMPTS = Path(__file__).with_name("prompts")
ANSWER = Template((PROMPTS / "answer.txt").read_text(encoding="utf-8"))
REFUSAL_PREFIX = "现有法条依据不足以回答"
STRUCTURE = {
    "condition": "先判断是否合法或是否成立，再列出法律规定的条件",
    "consequence": "列出可以主张的项目及由谁承担",
    "procedure": "按步骤、期限和受理机构说明",
    "calculation": "给出计算方法和计算基数",
    "definition": "先给出定义",
}
INTENT_ORDER = ("definition", "condition", "consequence", "calculation", "procedure")
INTENT_NAMES = {"consequence": "法律后果", "condition": "条件或合法性", "procedure": "程序",
                "calculation": "计算", "definition": "概念定义"}


def render_prompt(question, intents, evidence_ids, corpus, relation_lines=None, allowed_retry=None, invalid=None,
                  numbered=True):
    ordered = [intent for intent in INTENT_ORDER if intent in set(intents or ())]
    structure = "；".join(STRUCTURE[i] for i in ordered) if ordered else "先给结论，再分点说明理由"
    intent_line = f"问题类型：{'、'.join(INTENT_NAMES[i] for i in ordered)}\n" if ordered else ""
    relations = ""
    if relation_lines:
        relations = "\n证据法条之间的关系（来自法条知识图谱，只作理解参考）：\n" + "\n".join(f"- {line}" for line in relation_lines) + "\n"
    retry = ""
    if allowed_retry is not None:
        wrong = f"（上一次写了：{'、'.join(invalid)}）" if invalid else ""
        if numbered:
            retry = (f"\n注意：上一次回答引用了证据以外的法条或条号{wrong}。本次只能使用 [1]～[{len(evidence_ids)}]"
                     "，不得出现其他序号或条号。\n")
        else:
            retry = (f"\n注意：上一次回答引用了证据以外的法条或条号{wrong}。本次只能引用以下编号："
                     + "、".join(f"[{i}]" for i in allowed_retry) + "，编号逐字复制，不得出现其他条号。\n")
    return ANSWER.substitute(structure=structure, intent_line=intent_line, question=question,
                             evidence=corpus.evidence_block(evidence_ids, numbered), max=len(evidence_ids),
                             relations=relations, retry=retry)


def is_refusal(text):
    """4A/4B 的旧判定：回答以固定拒答句式开头。仅保留作新旧规则对比。"""
    return text.strip().startswith(REFUSAL_PREFIX)


REFUSAL_SENTENCE = REFUSAL_PREFIX + "这个问题"


def answer_kind(text):
    """4C 冻结的判定规则 (a)：返回 "refusal"、"partial" 或 "answer"。

    第一句恰好是“现有法条依据不足以回答这个问题。”，或是引用核对失败后的兜底说明
    （“现有法条依据不足以回答这个问题（……）。”），才算拒答；第一句不是固定句式、
    但回答中含“现有法条依据不足以回答”的，记为部分依据不足的回答。
    """
    first = next((s.strip() for s in split_sentences(text) if s.strip()), "")
    if first == REFUSAL_SENTENCE + "。" or first.startswith(REFUSAL_SENTENCE + "（"):
        return "refusal"
    return "partial" if REFUSAL_PREFIX in text else "answer"


def answer_kind_no_citation(text, corpus, numbering=None, allowed=None):
    """4C 第一版规则（已弃用，只作对比）：出现固定句式且整段没有有效结论引用才算拒答。

    含“供参考”的句子（拒答后附的参考条文列表）不算结论引用。
    """
    if REFUSAL_PREFIX not in text:
        return "answer"
    allowed = set(numbering or ()) if allowed is None else set(allowed)
    for sentence in split_sentences(text):
        if "供参考" in sentence:
            continue
        for citation in extract_citations(sentence, corpus, numbering):
            if citation.article_id in allowed and corpus.citable(citation.article_id):
                return "partial"
    return "refusal"


def refusal_text(evidence_ids, corpus, reason="这个问题", top=3):
    refs = "、".join(corpus.cite(i) for i in evidence_ids[:top])
    return f"{REFUSAL_PREFIX}{reason}。以下是检索到的最相关条文，仅供参考，不作结论：{refs}。"


def run_checked(timeline, allowed, corpus, numbering=None):
    """逐句核对一次生成。返回已推送的句子、首句时间、结束时间、是否通过、失败句。"""
    buffer, pushed, first_time = SentenceBuffer(), [], None
    end_time = 0.0
    for chunk, t in timeline:
        end_time = t
        for sentence in buffer.feed(chunk):
            check = check_sentence(sentence, allowed, corpus, numbering)
            if not check.ok:
                return {"ok": False, "pushed": pushed, "first": first_time, "end": t, "failed": check}
            pushed.append(sentence)
            first_time = t if first_time is None else first_time
    for sentence in buffer.flush():
        check = check_sentence(sentence, allowed, corpus, numbering)
        if not check.ok:
            return {"ok": False, "pushed": pushed, "first": first_time, "end": end_time, "failed": check}
        pushed.append(sentence)
        first_time = end_time if first_time is None else first_time
    return {"ok": True, "pushed": pushed, "first": first_time, "end": end_time, "failed": None}


def generate_answer(question, intents, evidence_ids, corpus, client, *, relation_lines=None, stage="answer",
                    numbered=True):
    """完整流程：生成 → 核对 → 必要时重生成一次 → 仍失败则输出依据不足说明。时间均相对生成开始。

    numbered=True（设计 v0.2）：证据按 [1]～[n] 编号，[n] 映射回第 n 条证据的 id 后核对；引用统计也用映射后的 id。
    """
    allowed = set(evidence_ids)
    numbering = list(evidence_ids) if numbered else None
    prompt = render_prompt(question, intents, evidence_ids, corpus, relation_lines, numbered=numbered)
    first = client.generate(stage, [{"role": "user", "content": prompt}])
    check1 = run_checked(first["chunks"], allowed, corpus, numbering)
    record = {"raw_text": first["text"], "raw_citations": cited_ids(first["text"], corpus, numbering),
              "regenerated": False, "failed": False, "events": []}
    offset = 0.0
    if check1["ok"]:
        final_text, first_time, end = first["text"], check1["first"], check1["end"]
    else:
        record["regenerated"] = True
        record["first_failure"] = {"sentence": check1["failed"].sentence,
                                   "invalid": [c.raw for c in check1["failed"].invalid]}
        record["events"].append("reset")
        offset = check1["end"]
        prompt2 = render_prompt(question, intents, evidence_ids, corpus, relation_lines,
                                allowed_retry=list(evidence_ids),
                                invalid=[c.raw for c in check1["failed"].invalid], numbered=numbered)
        second = client.generate(stage + "_retry", [{"role": "user", "content": prompt2}])
        check2 = run_checked(second["chunks"], allowed, corpus, numbering)
        record["retry_text"] = second["text"]
        first_time = check1["first"]
        if check2["ok"]:
            final_text, end = second["text"], offset + check2["end"]
            if first_time is None and check2["first"] is not None:
                first_time = offset + check2["first"]
        else:
            record["failed"] = True
            record["second_failure"] = {"sentence": check2["failed"].sentence,
                                        "invalid": [c.raw for c in check2["failed"].invalid]}
            final_text = refusal_text(evidence_ids, corpus, "这个问题（生成的回答未通过引用核对）")
            end = offset + check2["end"]
            first_time = end if first_time is None else first_time
    record.update({"final_text": final_text, "final_citations": cited_ids(final_text, corpus, numbering),
                   "answer_kind": answer_kind(final_text),
                   "refused": answer_kind(final_text) == "refusal",
                   "refused_old_rule": is_refusal(final_text),
                   "refused_no_citation_rule": answer_kind_no_citation(final_text, corpus, numbering, allowed) == "refusal",
                   "first_sentence_seconds": first_time,
                   "generation_seconds": end})
    return record
