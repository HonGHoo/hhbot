"""SQLite 数据库管理"""

import sqlite3
from pathlib import Path

_DB_PATH = Path("data/hhbot.db")
_db_conn: sqlite3.Connection | None = None


def get_db() -> sqlite3.Connection:
    """获取数据库连接 (单例)"""
    global _db_conn
    if _db_conn is None:
        _DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        _db_conn = sqlite3.connect(str(_DB_PATH))
        _db_conn.row_factory = sqlite3.Row
        _db_conn.execute("PRAGMA journal_mode=WAL")
        _init_tables(_db_conn)
    return _db_conn


def _init_tables(conn: sqlite3.Connection):
    """初始化所有表"""
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            group_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS ban_words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            group_id INTEGER NOT NULL,
            word TEXT NOT NULL,
            added_by INTEGER NOT NULL,
            UNIQUE(group_id, word)
        );
    """)
    conn.commit()
