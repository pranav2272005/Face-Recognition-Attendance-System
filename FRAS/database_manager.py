import os
import sqlite3
from contextlib import closing
from datetime import date, datetime

from config import CONFIG


class DatabaseManager:
    def __init__(self, db_path: str | None = None):
        self.db_path = db_path or os.path.join(CONFIG.base_dir, CONFIG.attendance_db_path)
        self._ensure_tables()

    def _conn(self):
        return sqlite3.connect(self.db_path)

    def _ensure_tables(self) -> None:
        with closing(self._conn()) as conn:
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL
                )
                """
            )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS attendance (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER NOT NULL,
                    name TEXT NOT NULL,
                    date TEXT NOT NULL,
                    time TEXT NOT NULL,
                    UNIQUE(student_id, date)
                )
                """
            )
            conn.commit()

    def upsert_student(self, student_id: int, name: str) -> None:
        with closing(self._conn()) as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT OR IGNORE INTO students (id, name) VALUES (?, ?)",
                (student_id, name),
            )
            conn.commit()

    def has_attendance_on_date(self, student_id: int, day: date) -> bool:
        day_str = day.strftime("%Y-%m-%d")
        with closing(self._conn()) as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT 1 FROM attendance WHERE student_id = ? AND date = ? LIMIT 1",
                (student_id, day_str),
            )
            return cur.fetchone() is not None

    def record_attendance(self, student_id: int, name: str) -> bool:
        """Return True if inserted, False if duplicate for same day."""
        now = datetime.now()
        day_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")

        with closing(self._conn()) as conn:
            cur = conn.cursor()
            try:
                cur.execute(
                    """
                    INSERT INTO attendance (student_id, name, date, time)
                    VALUES (?, ?, ?, ?)
                    """,
                    (student_id, name, day_str, time_str),
                )
                conn.commit()
                return True
            except sqlite3.IntegrityError:
                return False

