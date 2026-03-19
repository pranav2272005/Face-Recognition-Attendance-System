import os
import sqlite3
from contextlib import closing
import csv


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
from config import CONFIG

DB_PATH = os.path.join(BASE_DIR, CONFIG.attendance_db_path)
STUDENTS_CSV = os.path.join(BASE_DIR, CONFIG.student_details_csv)


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create tables if they don't exist and sync students from CSV."""
    with closing(get_connection()) as conn:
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
                time TEXT NOT NULL
            )
            """
        )
        conn.commit()

    sync_students_from_csv()


def sync_students_from_csv():
    """Upsert students from the StudentDetails CSV into the students table."""
    if not os.path.exists(STUDENTS_CSV):
        return

    with open(STUDENTS_CSV, newline="") as f, closing(get_connection()) as conn:
        reader = csv.DictReader(f)
        cur = conn.cursor()
        for row in reader:
            try:
                sid = int(row["Id"])
                name = row["Name"]
            except (KeyError, ValueError):
                continue
            cur.execute(
                "INSERT OR IGNORE INTO students (id, name) VALUES (?, ?)",
                (sid, name),
            )
        conn.commit()


def record_attendance(student_id: int, name: str, date: str, time_str: str):
    """Insert a single attendance record."""
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO attendance (student_id, name, date, time)
            VALUES (?, ?, ?, ?)
            """,
            (student_id, name, date, time_str),
        )
        conn.commit()


def get_today_attendance(today_str: str):
    """Return list of (student_id, name, date, time) for the given date."""
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT student_id, name, date, time
            FROM attendance
            WHERE date = ?
            ORDER BY time DESC
            """,
            (today_str,),
        )
        return cur.fetchall()


def get_stats(today_str: str):
    """Return (total_students, todays_attendance_count, entries_for_day)."""
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM students")
        total_students = cur.fetchone()[0]

        # Count distinct students who have attendance today
        cur.execute(
            "SELECT COUNT(DISTINCT student_id) FROM attendance WHERE date = ?",
            (today_str,),
        )
        todays_count = cur.fetchone()[0]

        # Total attendance entries (scans) for the day
        cur.execute(
            "SELECT COUNT(*) FROM attendance WHERE date = ?",
            (today_str,),
        )
        entries = cur.fetchone()[0]

        return total_students, todays_count, entries

