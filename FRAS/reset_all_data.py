import os
import sqlite3

from config import CONFIG


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _rm_files_in_dir(dir_path: str, *, keep: set[str] | None = None) -> int:
    keep = keep or set()
    if not os.path.isdir(dir_path):
        return 0
    removed = 0
    for name in os.listdir(dir_path):
        if name in keep:
            continue
        path = os.path.join(dir_path, name)
        if os.path.isfile(path):
            os.remove(path)
            removed += 1
    return removed


def reset() -> None:
    # 1) Remove captured training images
    training_dir = os.path.join(BASE_DIR, CONFIG.training_images_dir)
    removed_images = _rm_files_in_dir(training_dir)

    # 2) Remove trained model
    model_path = os.path.join(BASE_DIR, CONFIG.training_model_path)
    removed_model = 0
    if os.path.isfile(model_path):
        os.remove(model_path)
        removed_model = 1

    # 3) Clear StudentDetails CSV (keep only header)
    student_csv_dir = os.path.dirname(os.path.join(BASE_DIR, CONFIG.student_details_csv))
    os.makedirs(student_csv_dir, exist_ok=True)
    student_csv_path = os.path.join(BASE_DIR, CONFIG.student_details_csv)
    with open(student_csv_path, "w", newline="") as f:
        f.write("Id,Name\n")

    # 4) Clear attendance exports
    attendance_exports_dir = os.path.join(BASE_DIR, CONFIG.attendance_exports_dir)
    removed_exports = _rm_files_in_dir(attendance_exports_dir)

    # 5) Clear SQLite tables (keep schema)
    db_path = os.path.join(BASE_DIR, CONFIG.attendance_db_path)
    cleared_tables = 0
    if os.path.isfile(db_path):
        conn = sqlite3.connect(db_path)
        try:
            cur = conn.cursor()
            cur.execute("DELETE FROM attendance")
            cur.execute("DELETE FROM students")
            conn.commit()
            cleared_tables = 2
        finally:
            conn.close()

    print("Reset complete.")
    print(f"- Removed training images: {removed_images}")
    print(f"- Removed model file: {removed_model}")
    print("- Reset StudentDetails.csv to header only")
    print(f"- Removed attendance export CSVs: {removed_exports}")
    print(f"- Cleared SQLite tables: {cleared_tables}")


if __name__ == "__main__":
    reset()

