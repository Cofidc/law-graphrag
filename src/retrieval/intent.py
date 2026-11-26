import hashlib
import os
from dataclasses import dataclass
from pathlib import Path
from string import Template

from dotenv import load_dotenv

from src.kg.api import CachedCalls, DeepSeek, call_summary
from src.retrieval.graph import DATA, ROOT

KEYWORDS = {
    "consequence": ("赔", "补偿", "补助", "处罚", "罚款", "多少钱", "谁出", "谁承担", "双倍工资", "二倍工资"),
    "condition": ("合法吗", "合规", "算不算", "能不能", "是否", "要满足", "条件", "认定", "可以吗", "有效吗"),
    "procedure": ("仲裁", "起诉", "法院", "投诉", "程序", "期限", "时效", "不服", "怎么办", "去哪", "找哪个部门"),
    "calculation": ("怎么算", "如何计算", "计算", "基数", "工龄", "年限", "标准", "按几", "几个月", "几倍"),
    "definition": ("什么是", "是什么意思", "指什么", "具体是指", "如何定义", "的定义"),
}
INTENTS = frozenset(KEYWORDS)
OUTSIDE_KEYWORDS = ("股权激励", "期权行权", "个税税率", "离婚财产", "房屋租赁", "出入境签证")
TEMPLATE = Template(Path(__file__).with_name("intent_prompt.txt").read_text(encoding="utf-8"))


@dataclass(frozen=True)
class IntentPrediction:
    intents: frozenset[str]
    out_of_scope: bool
    source: str


def parse_prediction(value):
    if not isinstance(value, dict):
        return None
    intents, outside = value.get("intents"), value.get("out_of_scope")
    if (not isinstance(intents, list) or any(not isinstance(i, str) or i not in INTENTS for i in intents)
            or type(outside) is not bool or (not intents and not outside)):
        return None
    return IntentPrediction(frozenset(intents), outside, "deepseek")


def fallback_prediction(question):
    intents = {name for name, terms in KEYWORDS.items() if any(term in question for term in terms)}
    outside = any(term in question for term in OUTSIDE_KEYWORDS)
    return IntentPrediction(frozenset(intents or {"condition"}), outside, "keywords")


class IntentClassifier:
    def __init__(self, api=None, *, cache_only=False):
        if api is None:
            load_dotenv(ROOT / ".env")
            key = os.getenv("DEEPSEEK_API_KEY")
            api = CachedCalls(DeepSeek(key), DATA / "cache" / "dynamic", allow_network=bool(key) and not cache_only)
        self.api = api
        self.calls = []
        self.fallbacks = 0

    def classify(self, question):
        content = TEMPLATE.substitute(question=question)
        key = hashlib.sha256(content.encode("utf-8")).hexdigest()
        call = self.api.call("intent", key, content)
        self.calls.append(call)
        prediction = parse_prediction(call["value"])
        if prediction is None:
            self.fallbacks += 1
            return fallback_prediction(question)
        return prediction

    def summary(self):
        return {
            **call_summary(self.calls), "fallbacks": self.fallbacks,
            "billing_blocked": any(call.get("failure") == "billing_blocked" for call in self.calls),
        }
