"""问答服务（阶段 5 设计 5.1、5.2、5.5）：预加载检索与生成组件，按冻结流程产出 SSE 事件。

检索与 scripts/run_stage4.retrieve_all 同一路径：意图与检索并行（超时 5 秒）→ retrieval_ranks → rrf →
dynamic_rrf(ranks, hybrid, graph, INTENTS, ALL_INTENTS_MODE) 取前 10；生成走 stream_answer（上下文 F、短序号）。
"""
import threading
import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout

from src.generation.evidence import Corpus, RelationGraph
from src.generation.llm import BillingBlocked, StreamClient, StreamFailed
from src.generation.stream import stream_answer
from src.kg.api import CachedCalls, DeepSeek
from src.retrieval.corpus import read_jsonl
from src.retrieval.graph import DATA

from .subgraph import SubgraphBuilder, load_edges, load_nodes

INTENT_TIMEOUT = 5.0
GENERATION_CACHE = DATA / "cache" / "stage4" / "generation"
RECORDED_ANSWERS = DATA / "eval" / "test_stage4" / "v4" / "answers.jsonl"
TESTSET = DATA / "testset" / "testset_v1.jsonl"
# 示例题（设计 5.5）：单条、跨条（D 比 A 多召回 1 条）、程序、证据不足，末尾两道局限示例。
EXAMPLES = (
    ("N011", "怀孕八个月被排夜班", "单条法条", None),
    ("N016", "竞业限制管谁、管多久", "单条法条", None),
    ("N029", "员工手册能否作为辞退依据", "跨条推理", None),
    ("N024", "新员工拒签合同能否辞退", "跨条推理", None),
    ("N057", "仲裁受理与裁决期限", "程序问题", None),
    ("N081", "上海最低工资是多少", "证据不足（应拒答）", None),
    ("N018", "抢救 30 小时后去世算工伤吗", "局限示例", "系统把抢救 30 小时误判为超过 48 小时，体现引用核对管不了推理正确性"),
    ("N023", "抢救一天一夜后去世算工伤吗", "局限示例",
             "标准法条《工伤保险条例》第十五条（视同工伤）被图扩展的引用邻居挤出前 10 条证据，"
             "系统因证据中缺少该条而回答依据不足，属于检索漏召导致的误拒"),
)


def error_message(error):
    if isinstance(error, BillingBlocked):
        return "生成服务余额不足（HTTP 402），以下为检索到的相关法条"
    if isinstance(error, StreamFailed):
        if str(error) == "cache_miss":
            return "离线模式下该问题没有生成缓存，以下为检索到的相关法条"
        return f"生成服务请求失败（{error}），以下为检索到的相关法条"
    return f"生成出错（{type(error).__name__}: {error}）"


class QAService:
    def __init__(self, *, key=None, offline=False, replay_speed=1.0, log=print):
        from src.retrieval.dynamic import DynamicGraph
        from src.retrieval.intent import IntentClassifier
        from src.retrieval.search import SearchEngine

        self.offline = offline
        self.replay_speed = replay_speed
        self.log = log
        log("加载检索引擎（bge-m3 + BM25）……")
        self.engine = SearchEngine()
        self.graph = DynamicGraph.load(self.engine.documents)
        self.corpus = Corpus()
        self.nodes = load_nodes()
        self.edges = load_edges()
        self.relations = RelationGraph(self.corpus)
        self.builder = SubgraphBuilder(self.edges, self.nodes, self.corpus.cite)
        self.cached_classifier = IntentClassifier(
            CachedCalls(DeepSeek(None), DATA / "cache" / "dynamic", allow_network=False)
        )
        self.classifier = self.cached_classifier if offline or not key else IntentClassifier(
            CachedCalls(DeepSeek(key), DATA / "cache" / "dynamic")
        )
        self.client = StreamClient(key, GENERATION_CACHE, allow_network=not offline)
        self.pool = ThreadPoolExecutor(max_workers=4, thread_name_prefix="intent")
        self.retrieval_lock = threading.Lock()
        self.questions = {row["qid"]: row for row in read_jsonl(TESTSET)}
        self.supersedes, self.superseded_by = {}, {}
        for src, dst, relation in self.relations.relations:
            if relation == "SUPERSEDES":
                self.supersedes.setdefault(src, set()).add(dst)
                self.superseded_by.setdefault(dst, set()).add(src)

    # ---- 检索 ----
    def close(self):
        self.pool.shutdown(wait=False, cancel_futures=True)

    def retrieve(self, question, *, classifier=None):
        from src.retrieval.dynamic import ALL_INTENTS_MODE
        from src.retrieval.intent import INTENTS
        from src.retrieval.search import rrf

        started = time.perf_counter()
        future = self.pool.submit((classifier or self.classifier).classify, question)
        with self.retrieval_lock:
            ranks = self.engine.retrieval_ranks(question)
            hybrid = rrf(*ranks)
            ranking = self.engine.dynamic_rrf(ranks, hybrid, self.graph, INTENTS, ALL_INTENTS_MODE)
        seconds = time.perf_counter() - started
        try:
            prediction = future.result(timeout=max(0.0, INTENT_TIMEOUT - (time.perf_counter() - started)))
            intent = {"intents": sorted(prediction.intents), "out_of_scope": prediction.out_of_scope,
                      "source": prediction.source}
        except FutureTimeout:
            future.cancel()
            intent = {"intents": [], "out_of_scope": False, "source": "timeout"}
        return {"top": ranking[:10], "hybrid": [row["id"] for row in hybrid], "intent": intent,
                "seconds": round(seconds, 4)}

    def ask(self, question, cancel=None, started=None, *, client=None, speed=None, classifier=None):
        """同步生成器，产出 (事件名, 数据)。question 应已 strip。"""
        started = time.perf_counter() if started is None else started
        found = self.retrieve(question, classifier=classifier)
        if cancel is not None and cancel.is_set():
            return
        evidence = self.builder.evidence(found["top"], found["hybrid"])
        yield "retrieval", {"intents": found["intent"]["intents"], "out_of_scope": found["intent"]["out_of_scope"],
                            "evidence": evidence, "control": self.builder.control(self.graph, found["hybrid"], evidence),
                            "seconds": found["seconds"]}
        yield "graph", self.builder.graph(found["top"], evidence)
        try:
            yield from stream_answer(question, found["intent"]["intents"], [row["id"] for row in evidence],
                                     self.corpus, client or self.client,
                                     speed=self.replay_speed if speed is None else speed,
                                     cancel=cancel, started=started)
        except Exception as error:  # API 失败时前端保留证据和子图
            yield "error", {"message": error_message(error)}

    # ---- 其他接口 ----
    def examples(self):
        return [{"qid": qid, "question": self.questions[qid]["question"], "type": self.questions[qid]["type"],
                 "title": title, "group": group,
                 **({"limitation": note} if note else {})} for qid, title, group, note in EXAMPLES]

    def article(self, article_id):
        row = self.corpus.articles.get(article_id)
        if row is None:
            return None
        def refs(ids):
            return [{"id": i, "cite": self.corpus.cite(i) if i in self.corpus.articles else i} for i in sorted(ids)]

        return {"id": row["id"], "cite": row["cite"], "law": row["law"], "chapter": row.get("chapter"),
                "paragraphs": [{"no": p["no"], "text": p["text"], "items": p["items"], "status": p["status"]}
                               for p in row["paragraphs"]],
                "supersedes": refs(self.supersedes.get(article_id, ())),
                "superseded_by": refs(self.superseded_by.get(article_id, ()))}

    def self_check(self):
        """每道示例：在线前 10 顺序与评测记录（生成缓存所用证据）一致，离线能完整命中生成缓存。"""
        recorded = {}
        for row in read_jsonl(RECORDED_ANSWERS):
            if row["group"] == "D" and row["context"] == "F":
                recorded[row["qid"]] = row
        offline = StreamClient(None, GENERATION_CACHE, allow_network=False)
        lines, ok = [], True
        for qid, *_ in EXAMPLES:
            question = self.questions[qid]["question"].strip()
            events = list(self.ask(question, client=offline, speed=0, classifier=self.cached_classifier))
            evidence = [row["id"] for row in events[0][1]["evidence"]]
            saved = recorded.get(qid, {}).get("evidence")
            done = next((data for name, data in events if name == "done"), None)
            error = next((data["message"] for name, data in events if name == "error"), None)
            same = evidence == saved
            hit = done is not None and done["cache_hit"]
            kind = done["kind"] if done else None
            expected = recorded.get(qid, {}).get("answer", {}).get("answer_kind")
            good = same and hit and kind == expected
            ok = ok and good
            lines.append(f"[自检] {qid} 证据顺序{'一致' if same else '不一致'} · 生成缓存{'命中' if hit else '未命中'}"
                         f" · kind={kind}（评测记录 {expected}）" + ("" if good else f" ⚠ 警告 {error or ''}"))
        for line in lines:
            self.log(line)
        self.log("[自检] 全部示例通过" if ok else "[自检] ⚠ 有示例未通过，演示时可能缓存未命中")
        return ok, lines
