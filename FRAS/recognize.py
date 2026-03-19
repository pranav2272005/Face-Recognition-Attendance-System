import datetime
import os
import time

import cv2
import pandas as pd

import db
from config import CONFIG


#-------------------------
def recognize_attendence():
    db.init_db()
    # Lower = stricter, higher = more permissive (percentage shown as 100 - conf)
    PASS_THRESHOLD = 55
    recognizer = cv2.face.LBPHFaceRecognizer_create()  # cv2.createLBPHFaceRecognizer()
    recognizer.read(CONFIG.training_model_path)
    harcascadePath = CONFIG.haarcascade_path
    faceCascade = cv2.CascadeClassifier(harcascadePath)
    df = pd.read_csv(CONFIG.student_details_csv)
    font = cv2.FONT_HERSHEY_SIMPLEX
    col_names = ['Id', 'Name', 'Date', 'Time']
    attendance = pd.DataFrame(columns=col_names)

    # Initialize and start realtime video capture
    cam = cv2.VideoCapture(CONFIG.camera_index)
    cam.set(3, 640)  # set video width
    cam.set(4, 480)  # set video height
    # Define min window size to be recognized as a face
    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    while True:
        ret, im = cam.read()
        if not ret:
            break
        gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        faces = faceCascade.detectMultiScale(gray, 1.2, 5,minSize = (int(minW), int(minH)),flags = cv2.CASCADE_SCALE_IMAGE)
        for(x, y, w, h) in faces:
            cv2.rectangle(im, (x, y), (x+w, y+h), (10, 159, 255), 2)
            Id, conf = recognizer.predict(gray[y:y+h, x:x+w])

            # Default values
            name = "Unknown"
            label = "Unknown"

            if conf < 100:
                # Look up clean name from CSV
                name_series = df.loc[df['Id'] == Id, 'Name']
                if not name_series.empty:
                    name = str(name_series.iloc[0])

                confstr = "  {0}%".format(round(100 - conf))
                label = f"{Id}-{name}"
            else:
                confstr = "  {0}%".format(round(100 - conf))

            score = 100 - conf
            if score > PASS_THRESHOLD:
                ts = time.time()
                date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
                timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
                attendance.loc[len(attendance)] = [Id, name, date, timeStamp]

            display_text = label
            if score > PASS_THRESHOLD:
                display_text = display_text + " [Pass]"
                cv2.putText(im, display_text, (x+5,y-5), font, 1, (255, 255, 255), 2)
            else:
                cv2.putText(im, display_text, (x + 5, y - 5), font, 1, (255, 255, 255), 2)

            if score > PASS_THRESHOLD:
                cv2.putText(im, str(confstr), (x + 5, y + h - 5), font,1, (0, 255, 0),1 )
            elif score > 50:
                cv2.putText(im, str(confstr), (x + 5, y + h - 5), font, 1, (0, 255, 255), 1)
            else:
                cv2.putText(im, str(confstr), (x + 5, y + h - 5), font, 1, (0, 0, 255), 1)



        attendance = attendance.drop_duplicates(subset=['Id'], keep='first')
        cv2.imshow('Attendance', im)
        key = cv2.waitKey(1) & 0xFF
        # 'q' or ESC to quit
        if key == ord('q') or key == 27:
            break
    # Final cleanup before saving
    attendance = attendance.drop_duplicates(subset=["Id"], keep="first")

    # If nothing was confidently recognized, don't write empty files
    if attendance.empty:
        print("No attendance recorded in this session (no face passed the confidence threshold).")
        cam.release()
        cv2.destroyAllWindows()
        return

    ts = time.time()
    date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
    timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
    Hour, Minute, Second = timeStamp.split(":")
    os.makedirs(CONFIG.attendance_exports_dir, exist_ok=True)
    fileName = os.path.join(
        CONFIG.attendance_exports_dir,
        "Attendance_" + date + "_" + Hour + "-" + Minute + "-" + Second + ".csv",
    )
    attendance.to_csv(fileName, index=False)

    # Also persist to SQLite via db.py
    for _, row in attendance.iterrows():
        try:
            sid = int(row["Id"])
        except (ValueError, TypeError):
            continue
        name = str(row["Name"])
        db.record_attendance(sid, name, str(row["Date"]), str(row["Time"]))

    print(f"Attendance recorded: {len(attendance)} row(s) -> {fileName}")
    cam.release()
    cv2.destroyAllWindows()


