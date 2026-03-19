import csv
import os

import cv2

from config import CONFIG
from utils import setup_logger


def capture_faces(student_id: int, name: str) -> None:
    """
    Capture face samples for a student and append to StudentDetails CSV.

    Press 'q' to stop early.
    """
    logger = setup_logger(CONFIG.log_file)
    logger.info(f"Capture start: id={student_id} name={name}")

    os.makedirs(CONFIG.training_images_dir, exist_ok=True)
    os.makedirs(os.path.dirname(CONFIG.student_details_csv), exist_ok=True)

    cam = cv2.VideoCapture(CONFIG.camera_index)
    detector = cv2.CascadeClassifier(CONFIG.haarcascade_path)

    count = 0
    while True:
        ret, frame = cam.read()
        if not ret:
            logger.error("Camera read failed during capture.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector.detectMultiScale(gray, 1.3, 5, minSize=(30, 30))

        for (x, y, w, h) in faces:
            count += 1
            filename = f"{name}.{student_id}.{count}.jpg"
            path = os.path.join(CONFIG.training_images_dir, filename)
            cv2.imwrite(path, gray[y : y + h, x : x + w])

            cv2.rectangle(frame, (x, y), (x + w, y + h), (10, 159, 255), 2)
            cv2.putText(
                frame,
                f"{count}/{CONFIG.image_capture_count}",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

        cv2.imshow("Capture Faces", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q") or key == 27:
            break
        if count >= CONFIG.image_capture_count:
            break

    cam.release()
    cv2.destroyAllWindows()

    # Append student info to CSV (avoid duplicating header)
    file_exists = os.path.exists(CONFIG.student_details_csv)
    with open(CONFIG.student_details_csv, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists or os.path.getsize(CONFIG.student_details_csv) == 0:
            writer.writerow(["Id", "Name"])
        writer.writerow([student_id, name])

    logger.info(f"Capture done: saved_images={count}")

