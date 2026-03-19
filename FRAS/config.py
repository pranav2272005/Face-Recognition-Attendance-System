from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Config:
    # Camera / video
    camera_index: int = 0
    frame_resize_scale: float = 0.5
    process_every_n_frames: int = 2

    # Recognition (LBPH uses "distance"; score is approximated as 100 - distance)
    recognition_pass_score: float = 55.0

    # Anti-spoofing (optional)
    enable_anti_spoofing: bool = False
    blink_ear_threshold: float = 0.21
    blink_consecutive_frames: int = 3
    liveness_required_blinks: int = 1

    # Capture / training
    image_capture_count: int = 80

    # Attendance
    attendance_db_path: str = os.path.join("data", "attendance.db")
    attendance_cooldown_seconds: int = 60

    # Paths
    base_dir: str = os.path.dirname(os.path.abspath(__file__))
    haarcascade_path: str = "haarcascade_frontalface_default.xml"
    # Keep large/generated artifacts out of the repo root.
    data_dir: str = os.path.join("data")
    models_dir: str = os.path.join("models")

    training_images_dir: str = os.path.join("data", "training_images")
    training_model_path: str = os.path.join("models", "Trainner.yml")
    student_details_csv: str = os.path.join("data", "students.csv")
    attendance_exports_dir: str = os.path.join("data", "attendance_exports")

    # Logging
    log_file: str = os.path.join("logs", "system.log")


CONFIG = Config()

