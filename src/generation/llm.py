"""DeepSeek 流式生成客户端：记录每个分片的到达时间并缓存，离线实验按记录的时间线重放。"""
import hashlib
import json
import threading
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from src.kg.api import BASE_URL, now, write_json

GENERATION_MODEL = "deepseek-flash"
GRADER_MODEL = "deepseek-v4-pro"


class BillingBlocked(RuntimeError):
    pass


class StreamFailed(RuntimeError):
    pass


class StreamClient:
    def __init__(self, key, cache_dir, model=GENERATION_MODEL, *, allow_network=True, max_tokens=2048):
        self.key = key
        self.cache_dir = cache_dir
        self.model = model
        self.allow_network = allow_network and bool(key)
        self.max_tokens = max_tokens
        self.billing_blocked = False
        self.lock = threading.Lock()
        self.key_locks = {}
        self.records = []

    def request_body(self, messages):
        return {"model": self.model, "temperature": 0, "thinking": {"type": "disabled"}, "stream": True,
                "stream_options": {"include_usage": True}, "max_tokens": self.max_tokens, "messages": messages}

    def generate(self, stage, messages):
        """返回 {"chunks": [[文本, 相对秒数], ...], "text", "usage", "hit", ...}。"""
        body = self.request_body(messages)
        key = hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
        path = self.cache_dir / stage / f"{key}.json"
        with self.lock:
            key_lock = self.key_locks.setdefault(key, threading.Lock())
        # 同一请求只发一次：并发的相同提示词等待第一份结果并读缓存，保证同证据得到同一回答。
        with key_lock:
            if path.exists():
                cached = json.loads(path.read_text(encoding="utf-8"))
                result = {**cached, "hit": True}
            else:
                if self.billing_blocked:
                    raise BillingBlocked("HTTP 402")
                if not self.allow_network:
                    raise StreamFailed("cache_miss")
                result = self._call(body)
                write_json(path, {key: value for key, value in result.items() if key != "hit"})
                result["hit"] = False
        result["text"] = "".join(chunk for chunk, _ in result["chunks"])
        with self.lock:
            self.records.append({"stage": stage, "hit": result["hit"], "usage": result.get("usage") or {},
                                 "attempts": result.get("attempts", 1)})
        return result

    def _call(self, body):
        headers = {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json"}
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        errors = []
        for attempt in range(1, 4):
            started = time.perf_counter()
            chunks, usage, finish, model = [], None, None, None
            try:
                with urlopen(Request(BASE_URL + "/chat/completions", data=data, headers=headers), timeout=120) as resp:
                    for raw in resp:
                        line = raw.decode("utf-8").strip()
                        if not line.startswith("data:"):
                            continue
                        payload = line[5:].strip()
                        if payload == "[DONE]":
                            break
                        event = json.loads(payload)
                        model = event.get("model", model)
                        usage = event.get("usage") or usage
                        for choice in event.get("choices") or ():
                            text = (choice.get("delta") or {}).get("content")
                            if text:
                                chunks.append([text, round(time.perf_counter() - started, 4)])
                            finish = choice.get("finish_reason") or finish
                return {"model": self.model, "response_model": model, "called_at": now(), "request": body,
                        "chunks": chunks, "usage": usage, "finish_reason": finish,
                        "total_seconds": round(time.perf_counter() - started, 4), "attempts": attempt,
                        "request_errors": errors}
            except HTTPError as error:
                errors.append(f"HTTP {error.code}")
                if error.code == 402:
                    self.billing_blocked = True
                    raise BillingBlocked("HTTP 402") from None
            except (URLError, TimeoutError, ValueError, ConnectionError) as error:
                errors.append(type(error).__name__)
            if attempt < 3:
                time.sleep(2 ** (attempt - 1))
        raise StreamFailed("; ".join(errors))
