import sqlite3
from pathlib import Path
from datetime import datetime

DB = Path(__file__).resolve().parent.parent / "database" / "history.db"
def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB)
def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT, scan_type TEXT, target TEXT,
            risk TEXT, verdict TEXT, score INTEGER, indicators TEXT
        )""")
def save_scan(scan_type, target, result):
    with connect() as con:
        con.execute("INSERT INTO scans(created_at, scan_type, target, risk, verdict, score, indicators) VALUES(?,?,?,?,?,?,?)",
                    (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), scan_type, target[:300], result["risk"], result["verdict"], result["score"], " | ".join(result["indicators"])))
def get_scans(limit=100):
    with connect() as con:
        rows = con.execute("SELECT created_at, scan_type, target, risk, verdict, score, indicators FROM scans ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    keys = ["created_at", "scan_type", "target", "risk", "verdict", "score", "indicators"]
    return [dict(zip(keys, row)) for row in rows]
def clear_history():
    with connect() as con:
        con.execute("DELETE FROM scans")
