import logging
import os
import math


def setup_logger(log_file: str) -> logging.Logger:
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    logger = logging.getLogger("face_attendance")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        fmt = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
        )

        fh = logging.FileHandler(log_file)
        fh.setFormatter(fmt)
        fh.setLevel(logging.INFO)

        ch = logging.StreamHandler()
        ch.setFormatter(fmt)
        ch.setLevel(logging.INFO)

        logger.addHandler(fh)
        logger.addHandler(ch)

    return logger


def euclidean_dist(p1, p2) -> float:
    return math.dist(p1, p2)


def eye_aspect_ratio(eye_landmarks) -> float:
    """
    EAR computed from 6 eye landmarks:
      p1..p6 where p1-p4 is horizontal, p2-p6 and p3-p5 are vertical.
    """
    p1, p2, p3, p4, p5, p6 = eye_landmarks
    A = euclidean_dist(p2, p6)
    B = euclidean_dist(p3, p5)
    C = euclidean_dist(p1, p4)
    if C == 0:
        return 0.0
    return (A + B) / (2.0 * C)

