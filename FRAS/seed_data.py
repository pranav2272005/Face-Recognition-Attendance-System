import datetime

import db


def main():
    # Ensure tables and students are in sync with CSV
    db.init_db()

    # Some example attendance across a few dates
    today = datetime.date.today()
    dates = [
        today - datetime.timedelta(days=2),
        today - datetime.timedelta(days=1),
        today,
    ]

    examples = [
        (101, "Aarav"),
        (102, "Diya"),
        (103, "Krish"),
        (104, "Meera"),
        (105, "Ananya"),
        (106, "Arjun"),
        (138, "Pranav"),
    ]

    # Add one record per student for each date, at slightly different times
    for i, (sid, name) in enumerate(examples):
        for offset, d in enumerate(dates):
            date_str = d.strftime("%Y-%m-%d")
            # e.g. 09:0X:YY style times
            time_str = f"09:{(10 * offset + i) % 60:02d}:00"
            db.record_attendance(sid, name, date_str, time_str)

    print("Seeded sample students and attendance into SQLite.")


if __name__ == "__main__":
    main()

