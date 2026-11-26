"""登录与历史存储（阶段 5 设计 5.6）：SQLite，密码用 hashlib.pbkdf2_hmac，token 用 secrets。"""
import hashlib
import hmac
import json
import secrets
import sqlite3
import threading
from datetime import datetime

ITERATIONS = 200_000
SCHEMA = """
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL, salt TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS sessions (token TEXT PRIMARY KEY, user_id INTEGER NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL,
    question TEXT NOT NULL, result_json TEXT NOT NULL, kind TEXT, created_at TEXT NOT NULL);
"""


def now():
    return datetime.now().isoformat(timespec="seconds")


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), ITERATIONS).hex()


class Store:
    def __init__(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.lock = threading.Lock()
        with self.lock:
            self.db.executescript(SCHEMA)
            self.db.commit()

    def _execute(self, sql, params=()):
        with self.lock:
            cursor = self.db.execute(sql, params)
            self.db.commit()
            return cursor

    def _query(self, sql, params=()):
        with self.lock:
            return self.db.execute(sql, params).fetchall()

    # ---- 用户与会话 ----
    def create_user(self, username, password):
        """成功返回用户 id；用户名已存在返回 None。"""
        salt = secrets.token_hex(16)
        try:
            return self._execute("INSERT INTO users (username, password_hash, salt, created_at) VALUES (?, ?, ?, ?)",
                                 (username, hash_password(password, salt), salt, now())).lastrowid
        except sqlite3.IntegrityError:
            return None

    def has_user(self, username):
        return bool(self._query("SELECT 1 FROM users WHERE username = ?", (username,)))

    def verify(self, username, password):
        rows = self._query("SELECT id, password_hash, salt FROM users WHERE username = ?", (username,))
        if not rows:
            return None
        row = rows[0]
        return row["id"] if hmac.compare_digest(row["password_hash"], hash_password(password, row["salt"])) else None

    def create_session(self, user_id):
        token = secrets.token_urlsafe(32)
        self._execute("INSERT INTO sessions (token, user_id, created_at) VALUES (?, ?, ?)", (token, user_id, now()))
        return token

    def delete_session(self, token):
        self._execute("DELETE FROM sessions WHERE token = ?", (token,))

    def user_for_token(self, token):
        if not token:
            return None
        rows = self._query("SELECT users.id, users.username FROM sessions JOIN users ON users.id = sessions.user_id "
                           "WHERE sessions.token = ?", (token,))
        return {"id": rows[0]["id"], "username": rows[0]["username"]} if rows else None

    # ---- 历史 ----
    def add_history(self, user_id, question, result, kind):
        with self.lock, self.db:
            history_id = self.db.execute(
                "INSERT INTO history (user_id, question, result_json, kind, created_at) VALUES (?, ?, ?, ?, ?)",
                (user_id, question, "{}", kind, now()),
            ).lastrowid
            saved = {**result, "done": {**result["done"], "history_id": history_id}}
            self.db.execute("UPDATE history SET result_json = ? WHERE id = ?",
                            (json.dumps(saved, ensure_ascii=False), history_id))
        return history_id

    def list_history(self, user_id):
        rows = self._query("SELECT id, question, kind, created_at FROM history WHERE user_id = ? ORDER BY id DESC",
                           (user_id,))
        return [dict(row) for row in rows]

    def get_history(self, user_id, history_id):
        rows = self._query("SELECT id, question, result_json, created_at FROM history WHERE user_id = ? AND id = ?",
                           (user_id, history_id))
        if not rows:
            return None
        row = rows[0]
        return {"id": row["id"], "question": row["question"], "created_at": row["created_at"],
                "result": json.loads(row["result_json"])}

    def delete_history(self, user_id, history_id):
        return self._execute("DELETE FROM history WHERE user_id = ? AND id = ?", (user_id, history_id)).rowcount > 0
