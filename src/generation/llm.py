"""DeepSeek 流式生成客户端：记录每个分片的到达时间并缓存，离线实验按记录的时间线重放。"""
import hashlib
import json
import queue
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

    def cache_path(self, stage, messages):
        """与 generate 相同的请求体和缓存键，返回 (请求体, 缓存文件路径)。"""
        body = self.request_body(messages)
        key = hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
        return body, self.cache_dir / stage / f"{key}.json"

    def stream(self, stage, messages, *, speed=1.0, cancel=None, info=None):
        """流式版 generate：逐个 yield (文本分片, 相对秒数)。

        命中缓存时按记录的时间线重放（speed 为倍速，<=0 表示不等待）；未命中时由后台线程边收边推，
        收完后按与 generate 相同的格式和键写缓存（调用方提前停止读取时，后台线程仍会收完并写缓存）。
        cancel 为 threading.Event，置位后停止推送。info 字典里写入 hit。
        """
        info = {} if info is None else info
        body, path = self.cache_path(stage, messages)
        if cancel is not None and cancel.is_set():
            return
        if path.exists():
            cached = json.loads(path.read_text(encoding="utf-8"))
            info["hit"] = True
            yield from self._replay(stage, cached, speed, cancel)
            return
        if self.billing_blocked:
            raise BillingBlocked("HTTP 402")
        if not self.allow_network:
            raise StreamFailed("cache_miss")
        info["hit"] = False
        channel = queue.Queue()
        threading.Thread(target=self._stream_worker, args=(stage, body, path, channel, cancel), daemon=True).start()
        while True:
            try:
                kind, value = channel.get(timeout=0.2)
            except queue.Empty:
                if cancel is not None and cancel.is_set():
                    return
                continue
            if kind == "chunk":
                if cancel is not None and cancel.is_set():
                    return
                yield value
            elif kind == "hit":
                info["hit"] = True
                yield from self._replay(stage, value, speed, cancel)
                return
            elif kind == "done":
                return
            else:
                raise value

    def _replay(self, stage, cached, speed, cancel):
        with self.lock:
            self.records.append({"stage": stage, "hit": True, "usage": cached.get("usage") or {},
                                 "attempts": cached.get("attempts", 1)})
        started = time.perf_counter()
        for text, t in cached["chunks"]:
            delay = started + t / speed - time.perf_counter() if speed > 0 else 0
            if cancel is not None:
                if cancel.wait(max(0, delay)):
                    return
            elif delay > 0:
                time.sleep(delay)
            yield text, t

    def _stream_worker(self, stage, body, path, channel, cancel):
        key = path.stem
        with self.lock:
            key_lock = self.key_locks.setdefault(key, threading.Lock())
        try:
            with key_lock:
                if path.exists():  # 并发的相同请求已写好缓存
                    channel.put(("hit", json.loads(path.read_text(encoding="utf-8"))))
                    return
                if cancel is not None and cancel.is_set():
                    channel.put(("done", None))
                    return
                if self.billing_blocked:
                    raise BillingBlocked("HTTP 402")
                result = self._stream_call(body, channel)
                write_json(path, result)
            with self.lock:
                self.records.append({"stage": stage, "hit": False, "usage": result.get("usage") or {},
                                     "attempts": result.get("attempts", 1)})
            channel.put(("done", None))
        except Exception as error:  # 交给读取方抛出
            channel.put(("error", error))

    def _stream_call(self, body, channel):
        """与 _call 相同的请求和记录格式，每收到一个分片就放入 channel；已推送过分片后不再重试。"""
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
                                chunk = [text, round(time.perf_counter() - started, 4)]
                                chunks.append(chunk)
                                channel.put(("chunk", tuple(chunk)))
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
            if chunks:
                break
            if attempt < 3:
                time.sleep(2 ** (attempt - 1))
        raise StreamFailed("; ".join(errors))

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
