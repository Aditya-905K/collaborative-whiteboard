import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()
DB_PATH = os.getenv("DB_PATH", "whiteboard.db")
SCHEMA = Path(__file__).parent.parent / "database" / "schema.sql"


def query(sql, args=()):
    """Run one statement, commit, and return (rows, changed_count)."""
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        cursor = conn.execute(sql, args)
        return cursor.fetchall(), cursor.rowcount


def init_db():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.executescript(SCHEMA.read_text())


def add_stroke(room, owner, stroke):
    sql = "INSERT OR IGNORE INTO strokes (id, room, owner, data) VALUES (?, ?, ?, ?)"
    return query(sql, (stroke["id"], room, owner, json.dumps(stroke)))[1] == 1


def get_strokes(room):
    rows, _ = query("SELECT data FROM strokes WHERE room = ? ORDER BY seq", (room,))
    return [json.loads(row[0]) for row in rows]


def undo_stroke(room, owner):
    rows, _ = query(
        "SELECT seq, id FROM strokes WHERE room = ? AND owner = ? ORDER BY seq DESC LIMIT 1",
        (room, owner),
    )
    if not rows:
        return None
    query("DELETE FROM strokes WHERE seq = ?", (rows[0][0],))
    return rows[0][1]


def clear_room(room):
    query("DELETE FROM strokes WHERE room = ?", (room,))
