import hashlib
import json
import threading
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from string import Template
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE_URL = "https://api.deepseek.com"
MODEL = "deepseek-flash"
PRICING_URL = "https://api-docs.deepseek.com/quick_start/pricing/"
PROMPTS = Path(__file__).with_name("prompts")
TOKEN_FIELDS = ("prompt_cache_hit_tokens", "prompt_cache_miss_tokens", "completion_tokens")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=path.parent,
                            suffix=".tmp", delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(text)
            stream.close()
            temp.replace(path)
        finally:
            stream.close()
            temp.unlink(missing_ok=True)


def write_json(path, value):
    atomic_write(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def prompt(stage, **values):
    return Template((PROMPTS / f"{stage}.txt").read_text(encoding="utf-8")).substitute(values)


class RequestFailed(RuntimeError):
    pass


class DeepSeek:
    def __init__(self, key):
        self.key = key

    def request(self, endpoint, payload=None):
        if not self.key:
            raise RequestFailed("缺少 DEEPSEEK_API_KEY 环境变量。")
        headers = {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json"}
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
        try:
            with urlopen(Request(BASE_URL + endpoint, data=data, headers=headers), timeout=90) as response:
                return json.load(response)
        except HTTPError as error:
            raise RequestFailed(f"HTTP {error.code}") from None
        except (URLError, TimeoutError, ValueError) as error:
            raise RequestFailed(type(error).__name__) from None

    def list_models(self):
        return [row["id"] for row in self.request("/models")["data"]]

    def complete(self, payload):
        return self.request("/chat/completions", payload)


class CachedCalls:
    def __init__(self, client, raw_dir, model=MODEL, *, allow_network=True):
        self.client = client
        self.raw_dir = raw_dir
        self.model = model
        self.allow_network = allow_network
        self.billing_blocked = False
        self._lock = threading.Lock()
        self._key_locks = {}

    def has_cache(self, stage, key):
        return self.cache_path(stage, key).exists()

    def cache_path(self, stage, key):
        return self.raw_dir / stage / (key.replace(":", "_") + ".json")

    def call(self, stage, key, content):
        # 同一缓存键的并发调用串行执行：只发一次请求，其余等待后读缓存，
        # 避免多个线程同时写同一缓存文件（Windows 上文件替换会报 PermissionError）。
        with self._lock:
            key_lock = self._key_locks.setdefault((stage, key), threading.Lock())
        with key_lock:
            return self._call_unlocked(stage, key, content)

    def _call_unlocked(self, stage, key, content):
        prompt_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()
        request = {
            "model": self.model,
            "temperature": 0,
            "thinking": {"type": "disabled"},
            "response_format": {"type": "json_object"},
            "max_tokens": 4096 if stage in (
                "extract", "sanctions_candidates", "v11_list", "v11_list_retry", "v11_missing", "grade"
            ) else 1024,
            "messages": [{"role": "user", "content": content}],
        }
        path = self.cache_path(stage, key)
        if path.exists():
            cached = json.loads(path.read_text(encoding="utf-8"))
            if cached.get("prompt_hash") == prompt_hash and cached.get("request") == request:
                return self.parse(cached, hit=True, attempts=0, errors=[])
            request_identity = hashlib.sha256(
                json.dumps(request, ensure_ascii=False, sort_keys=True).encode("utf-8")
            ).hexdigest()
            path = path.with_name(f"{path.stem}--{request_identity}.json")
            if path.exists():
                cached = json.loads(path.read_text(encoding="utf-8"))
                return self.parse(cached, hit=True, attempts=0, errors=[])

        if not self.allow_network or self.billing_blocked:
            return {"attempts": 0, "errors": [], "value": None,
                    "failure": "billing_blocked" if self.billing_blocked else "cache_miss"}
        errors = []
        for attempt in range(1, 4):
            try:
                response = self.client.complete(request)
                break
            except RequestFailed as error:
                errors.append(str(error))
                if str(error) == "HTTP 402":
                    self.billing_blocked = True
                    return {"attempts": attempt, "errors": errors, "failure": "billing_blocked", "value": None}
                if attempt < 3:
                    time.sleep(2 ** (attempt - 1))
        else:
            return {"attempts": 3, "errors": errors, "failure": "request_failed", "value": None}

        cached = {
            "model": self.model, "called_at": now(), "prompt_hash": prompt_hash,
            "request": request, "response": response, "attempts": attempt, "request_errors": errors,
        }
        write_json(path, cached)
        return self.parse(cached, hit=False, attempts=attempt, errors=errors)

    @staticmethod
    def parse(cached, hit, attempts, errors):
        response = cached["response"]
        result = {
            "hit": hit, "attempts": attempts, "errors": errors, "date": cached["called_at"][:10],
            "generation_attempts": cached.get("attempts", 1),
            "generation_errors": cached.get("request_errors", []),
        }
        try:
            result.update({"response_model": response.get("model"), "usage": response.get("usage") or {}})
            choice = response["choices"][0]
            if choice.get("finish_reason") == "length":
                raise ValueError("truncated")
            value = json.loads(choice["message"]["content"])
            if not isinstance(value, dict):
                raise ValueError("expected JSON object")
        except (AttributeError, KeyError, IndexError, TypeError, ValueError):
            return {**result, "failure": "invalid_response_json", "value": None}
        return {**result, "value": value}


def call_summary(records):
    counts = Counter(attempts=0, generation_attempts=0, cache_hits=0, responses=0)
    usage, current_usage = Counter(), Counter()
    dates, response_models = set(), set()
    for record in records:
        counts["attempts"] += record["attempts"]
        counts["generation_attempts"] += record.get("generation_attempts", record["attempts"])
        counts["cache_hits"] += int(record.get("hit", False))
        if record.get("date"):
            dates.add(record["date"])
            counts["responses"] += 1
        if record.get("response_model"):
            response_models.add(record["response_model"])
        tokens = record.get("usage", {})
        record_usage = {key: tokens.get(key, 0) for key in TOKEN_FIELDS}
        if "prompt_cache_miss_tokens" not in tokens:
            record_usage["prompt_cache_miss_tokens"] = tokens.get("prompt_tokens", 0)
        usage.update(record_usage)
        if not record.get("hit"):
            current_usage.update(record_usage)
    # Peak rates give an upper estimate even when some requests ran off-peak.
    rates = dict(zip(TOKEN_FIELDS, (0.006, 0.30, 1.20)))

    def cost(tokens):
        return round(sum(tokens[field] * rates[field] for field in rates) / 1_000_000, 6)

    return {
        **counts, "call_dates_utc": sorted(dates), "response_models": sorted(response_models),
        "usage": dict(usage), "new_usage": dict(current_usage),
        "estimated_peak_usd": cost(usage), "estimated_new_peak_usd": cost(current_usage),
        "pricing": {"url": PRICING_URL, "peak_usd_per_million": rates},
    }

