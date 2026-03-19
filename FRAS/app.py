import datetime
import os
import io
import csv
import sqlite3

from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    Response,
    jsonify,
    request,
)

import db


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
from config import CONFIG

DB_PATH = os.path.join(BASE_DIR, CONFIG.attendance_db_path)

app = Flask(__name__)


def get_connection():
    return sqlite3.connect(DB_PATH)


@app.before_request
def ensure_db():
    # Make sure tables exist and students are synced before each request
    db.init_db()


@app.route("/")
def index():
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    # Selected date via ?date=YYYY-MM-DD, defaults to today
    today = datetime.date.today().strftime("%Y-%m-%d")
    selected_date = request.args.get("date") or today

    # Fetch attendance from SQLite for selected date
    records = db.get_today_attendance(selected_date)
    total_students, todays_count, entries = db.get_stats(selected_date)

    # records is list of (student_id, name, date, time) for that date
    return render_template(
        "dashboard.html",
        today=today,
        selected_date=selected_date,
        attendance=records,
        total_students=total_students,
        todays_count=todays_count,
        entry_count=entries,
    )


@app.route("/api/dashboard")
def dashboard_api():
    """JSON data for AJAX auto-refresh on the dashboard."""
    today = datetime.date.today().strftime("%Y-%m-%d")
    selected_date = request.args.get("date") or today
    records = db.get_today_attendance(selected_date)
    total_students, todays_count, entries = db.get_stats(selected_date)

    data = {
        "today": today,
        "selected_date": selected_date,
        "total_students": total_students,
        "todays_count": todays_count,
        "entry_count": entries,
        "attendance": [
            {
                "id": sid,
                "name": name,
                "date": date_str,
                "time": time_str,
            }
            for sid, name, date_str, time_str in records
        ],
    }
    return jsonify(data)


@app.route("/export")
def export_today():
    today = datetime.date.today().strftime("%Y-%m-%d")
    records = db.get_today_attendance(today)

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Id", "Name", "Date", "Time"])
    for sid, name, date_str, time_str in records:
        writer.writerow([sid, name, date_str, time_str])

    output.seek(0)
    filename = f"attendance_{today}.csv"
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": f"attachment; filename={filename}"
        },
    )


@app.route("/students")
def students():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, name FROM students ORDER BY id")
        rows = cur.fetchall()
    return render_template("students.html", students=rows)


if __name__ == "__main__":
    app.run(debug=True)

