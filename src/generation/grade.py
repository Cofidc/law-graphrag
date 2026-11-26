"""要点评分（设计 6.3）：评分模型逐要点判断 covered，并给出回答中的依据句。"""
import hashlib
from pathlib import Path
from string import Template

GRADE = Template((Path(__file__).with_name("prompts") / "grade.txt").read_text(encoding="utf-8"))


def grade_prompt(question, points, answer):
    listed = "\n".join(f"{index}. {point}" for index, point in enumerate(points, 1))
    return GRADE.substitute(question=question, points=listed, answer=answer)


def parse_grade(value, count):
    if not isinstance(value, dict) or not isinstance(value.get("points"), list) or len(value["points"]) != count:
        return None
    out = []
    for item in value["points"]:
        if not isinstance(item, dict) or type(item.get("covered")) is not bool:
            return None
        out.append({"covered": item["covered"], "evidence": str(item.get("evidence") or "")})
    return out


def grade_answer(question, points, answer, calls):
    """calls 为 src.kg.api.CachedCalls（模型设为评分模型）。返回逐要点结果，失败返回 None。"""
    content = grade_prompt(question, points, answer)
    key = hashlib.sha256(content.encode("utf-8")).hexdigest()
    call = calls.call("grade", key, content)
    return parse_grade(call["value"], len(points)), call
