from datetime import datetime, timedelta, date

from config import CONFIG
from database_manager import DatabaseManager


class AttendanceManager:
    def __init__(self, db: DatabaseManager, logger):
        self.db = db
        self.logger = logger
        self._last_mark_time: dict[int, datetime] = {}

    def can_mark(self, student_id: int) -> bool:
        last = self._last_mark_time.get(student_id)
        if last is None:
            return True
        return (datetime.now() - last) >= timedelta(seconds=CONFIG.attendance_cooldown_seconds)

    def mark(self, student_id: int, name: str) -> bool:
        if not self.can_mark(student_id):
            return False

        if self.db.has_attendance_on_date(student_id, date.today()):
            return False

        inserted = self.db.record_attendance(student_id, name)
        if inserted:
            self._last_mark_time[student_id] = datetime.now()
        return inserted

