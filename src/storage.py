"""콘텐츠 큐 / 발행 이력 저장소 (SQLite).

상태 흐름: queued -> published (또는 drafted: 네이버/티스토리 초안 생성 완료)
"""
import json
import sqlite3
from datetime import datetime, timezone

from .config import DATA_DIR

DB_PATH = DATA_DIR / "content.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS contents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    topic TEXT NOT NULL,
    platform TEXT NOT NULL,
    payload TEXT NOT NULL,        -- 플랫폼별 생성 결과(JSON)
    status TEXT NOT NULL DEFAULT 'queued',
    created_at TEXT NOT NULL,
    published_at TEXT,
    result TEXT                   -- 발행 결과(게시물 ID, 초안 파일 경로 등)
);
CREATE TABLE IF NOT EXISTS used_topics (
    topic TEXT PRIMARY KEY,
    used_at TEXT NOT NULL
);
"""


def _conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def enqueue(topic: str, platform: str, payload: dict) -> int:
    with _conn() as conn:
        cur = conn.execute(
            "INSERT INTO contents (topic, platform, payload, created_at) VALUES (?, ?, ?, ?)",
            (topic, platform, json.dumps(payload, ensure_ascii=False), _now()),
        )
        return cur.lastrowid


def next_queued(platform: str) -> dict | None:
    with _conn() as conn:
        row = conn.execute(
            "SELECT * FROM contents WHERE platform = ? AND status = 'queued' ORDER BY id LIMIT 1",
            (platform,),
        ).fetchone()
    if not row:
        return None
    item = dict(row)
    item["payload"] = json.loads(item["payload"])
    return item


def mark_done(content_id: int, status: str, result: str) -> None:
    with _conn() as conn:
        conn.execute(
            "UPDATE contents SET status = ?, published_at = ?, result = ? WHERE id = ?",
            (status, _now(), result, content_id),
        )


def list_queue() -> list[dict]:
    with _conn() as conn:
        rows = conn.execute(
            "SELECT id, topic, platform, status, created_at FROM contents "
            "WHERE status = 'queued' ORDER BY id"
        ).fetchall()
    return [dict(r) for r in rows]


def list_history(limit: int = 30) -> list[dict]:
    with _conn() as conn:
        rows = conn.execute(
            "SELECT id, topic, platform, status, published_at, result FROM contents "
            "WHERE status != 'queued' ORDER BY published_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]


def pick_unused_topic(topics: list[str]) -> str | None:
    """주제 풀에서 아직 사용하지 않은 주제를 하나 고른다. 전부 썼으면 초기화."""
    with _conn() as conn:
        used = {r["topic"] for r in conn.execute("SELECT topic FROM used_topics")}
        unused = [t for t in topics if t not in used]
        if not unused:
            conn.execute("DELETE FROM used_topics")
            unused = topics
        if not unused:
            return None
        topic = unused[0]
        conn.execute(
            "INSERT OR REPLACE INTO used_topics (topic, used_at) VALUES (?, ?)",
            (topic, _now()),
        )
        return topic
