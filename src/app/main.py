"""FastAPI 应用（阶段 5 设计第 5 节）：SSE 问答、法条、示例题、登录与历史，可选托管 web/dist。

service 需要提供 ask(question, cancel=, started=)（同步生成器，产出 (事件名, 数据)）、examples()、article(id)。
同步生成器放在线程池里跑，经 asyncio.Queue 桥接到异步 SSE 输出，不阻塞事件循环。
"""
import asyncio
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import FileResponse, HTMLResponse, StreamingResponse
from pydantic import BaseModel
from starlette.concurrency import run_in_threadpool

from src.retrieval.graph import DATA, ROOT

from .store import Store

DB_PATH = DATA / "app.db"
STATIC_DIR = ROOT / "web" / "dist"
COOKIE = "session"
COOKIE_AGE = 30 * 24 * 3600
NOT_BUILT = "前端未构建，请在 web 目录运行 npm run build"


class AskBody(BaseModel):
    question: str


class Credentials(BaseModel):
    username: str
    password: str


def sse(name, data):
    return f"event: {name}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


def create_app(service, *, db_path=DB_PATH, static_dir=STATIC_DIR, demo_user=True):
    store = Store(Path(db_path))
    if demo_user and not store.has_user("demo"):
        store.create_user("demo", "demo123")
    executor = ThreadPoolExecutor(max_workers=8, thread_name_prefix="ask")

    @asynccontextmanager
    async def lifespan(app):
        try:
            yield
        finally:
            executor.shutdown(wait=False, cancel_futures=True)
            store.db.close()
            close = getattr(service, "close", None)
            if close is not None:
                close()

    app = FastAPI(title="劳动争议 GraphRAG 问答系统", lifespan=lifespan)
    app.state.store = store
    app.state.service = service

    def current_user(request):
        return store.user_for_token(request.cookies.get(COOKIE))

    def require_user(request):
        user = current_user(request)
        if user is None:
            raise HTTPException(401, "未登录")
        return user

    # ---- 问答 ----
    @app.post("/api/ask")
    async def ask(body: AskBody, request: Request):
        question = body.question.strip()  # 与评测一致，保证缓存命中
        if not question:
            raise HTTPException(400, "问题不能为空")
        started = time.perf_counter()
        user = await run_in_threadpool(current_user, request)
        cancel = threading.Event()
        loop = asyncio.get_running_loop()
        channel = asyncio.Queue()

        def put(item):
            try:
                loop.call_soon_threadsafe(channel.put_nowait, item)
            except RuntimeError:  # 事件循环已关闭
                cancel.set()

        def worker():
            try:
                if cancel.is_set():
                    return
                for event in service.ask(question, cancel=cancel, started=started):
                    if cancel.is_set():
                        break
                    put(event)
            except Exception as error:
                put(("error", {"message": f"服务内部错误（{type(error).__name__}: {error}）"}))
            finally:
                put(None)

        async def events():
            snapshot = {"retrieval": None, "graph": None, "sentences": [], "done": None}
            loop.run_in_executor(executor, worker)
            try:
                while True:
                    item = await channel.get()
                    if item is None:
                        break
                    name, data = item
                    if name == "sentence":
                        snapshot["sentences"].append(data)
                    elif name == "reset":
                        snapshot["sentences"] = []
                    elif name in ("retrieval", "graph"):
                        snapshot[name] = data
                    elif name == "done":
                        data = dict(data)
                        snapshot["done"] = data
                        if user is not None:
                            data["history_id"] = await run_in_threadpool(
                                store.add_history, user["id"], question, snapshot, data["kind"],
                            )
                    yield sse(name, data)
            finally:
                cancel.set()  # 客户端断开或结束：停止推送

        return StreamingResponse(events(), media_type="text/event-stream",
                                 headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})

    @app.get("/api/examples")
    def examples():
        return service.examples()

    @app.get("/api/articles/{article_id}")
    def article(article_id: str):
        row = service.article(article_id)
        if row is None:
            raise HTTPException(404, "法条不存在")
        return row

    # ---- 登录 ----
    def login_response(response, user_id, username):
        token = store.create_session(user_id)
        response.set_cookie(COOKIE, token, max_age=COOKIE_AGE, httponly=True, samesite="lax")
        return {"username": username}

    @app.post("/api/register")
    def register(body: Credentials, response: Response):
        username = body.username.strip()
        if not 1 <= len(username) <= 32:
            raise HTTPException(400, "用户名长度应为 1～32 个字符")
        if len(body.password) < 6:
            raise HTTPException(400, "密码至少 6 位")
        user_id = store.create_user(username, body.password)
        if user_id is None:
            raise HTTPException(409, "用户名已存在")
        return login_response(response, user_id, username)

    @app.post("/api/login")
    def login(body: Credentials, response: Response):
        username = body.username.strip()
        user_id = store.verify(username, body.password)
        if user_id is None:
            raise HTTPException(401, "用户名或密码错误")
        return login_response(response, user_id, username)

    @app.post("/api/logout")
    def logout(request: Request, response: Response):
        store.delete_session(request.cookies.get(COOKIE))
        response.delete_cookie(COOKIE)
        return {"ok": True}

    @app.get("/api/me")
    def me(request: Request):
        return {"username": require_user(request)["username"]}

    # ---- 历史 ----
    @app.get("/api/history")
    def history(request: Request):
        return store.list_history(require_user(request)["id"])

    @app.get("/api/history/{history_id}")
    def history_item(history_id: int, request: Request):
        row = store.get_history(require_user(request)["id"], history_id)
        if row is None:
            raise HTTPException(404, "历史记录不存在")
        return row

    @app.delete("/api/history/{history_id}")
    def delete_history(history_id: int, request: Request):
        if not store.delete_history(require_user(request)["id"], history_id):
            raise HTTPException(404, "历史记录不存在")
        return {"ok": True}

    # ---- 前端 ----
    static_dir = Path(static_dir) if static_dir else None
    if static_dir is not None and (static_dir / "index.html").is_file():
        root = static_dir.resolve()

        @app.get("/{path:path}", include_in_schema=False)
        def spa(path: str):
            if path == "api" or path.startswith("api/"):
                raise HTTPException(404, "接口不存在")
            target = (root / path).resolve()
            if path and target.is_file() and root in target.parents:
                return FileResponse(target)
            return FileResponse(root / "index.html")  # SPA 回退
    else:
        @app.get("/", include_in_schema=False)
        def not_built():
            return HTMLResponse(f"<!doctype html><meta charset=\"utf-8\"><p>{NOT_BUILT}</p>")

    return app
