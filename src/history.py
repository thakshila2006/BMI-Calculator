import sqlite3
from datetime import datetime, timezone

class HistoryStore:
    def __init__(self, db_path):
        self.db = sqlite3.connect(db_path)
        self.db.row_factory = sqlite3.Row
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS measurements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                age INTEGER NOT NULL,
                gender TEXT NOT NULL,
                height_cm REAL NOT NULL,
                weight_kg REAL NOT NULL,
                bmi REAL NOT NULL,
                category TEXT NOT NULL,
                recommendation TEXT NOT NULL
            )
        """)
        self.db.commit()

    def add(self, result):
        self.db.execute("""
            INSERT INTO measurements
            (created_at, age, gender, height_cm, weight_kg, bmi, category, recommendation)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            datetime.now(timezone.utc).astimezone().isoformat(timespec="minutes"),
            result["age"], result["gender"], result["height_cm"], result["weight_kg"],
            result["bmi"], result["category"], result["recommendation"]
        ))
        self.db.commit()

    def recent(self, limit=30):
        rows = self.db.execute(
            "SELECT * FROM measurements ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]

    def close(self):
        self.db.close()
