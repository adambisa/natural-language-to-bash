import sqlite3
from pathlib import Path

DB = Path.home() / ".cache" / "nlbash" / "cache.db"
_conn = None


def connect() -> sqlite3.Connection:
    global _conn

    if _conn is None:
        DB.parent.mkdir(parents=True, exist_ok=True)
        _conn = sqlite3.connect(DB, check_same_thread=False)
        _conn.execute("CREATE TABLE IF NOT EXISTS llm_cache (key TEXT PRIMARY KEY, response TEXT NOT NULL)")

    return _conn


def fetch_cached(key: str) -> str | None:
    row = connect().execute("SELECT response FROM llm_cache WHERE key = ?", (key,)).fetchone()
    return row[0] if row else None

def insert_cached(key: str, response: str) -> None:
    conn = connect()
    conn.execute("INSERT OR REPLACE INTO llm_cache VALUES (?, ?)", (key, response))
    conn.commit()