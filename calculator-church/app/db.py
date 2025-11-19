import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / 'data' / 'history.db'
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

CREATE_SQL = '''
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expression TEXT NOT NULL,
    result TEXT NOT NULL,
    created_at TEXT NOT NULL
);
'''

class HistoryDB:
    def __init__(self, path=DB_PATH):
        self.conn = sqlite3.connect(path)
        self.conn.execute(CREATE_SQL)
        self.conn.commit()

    def add(self, expression: str, result: str):
        now = datetime.utcnow().isoformat() + 'Z'
        self.conn.execute('INSERT INTO history (expression, result, created_at) VALUES (?, ?, ?)',
                          (expression, result, now))
        self.conn.commit()

    def last(self, limit: int = 50):
        cur = self.conn.execute('SELECT id, expression, result, created_at FROM history ORDER BY id DESC LIMIT ?', (limit,))
        return cur.fetchall()

    def close(self):
        self.conn.close()
