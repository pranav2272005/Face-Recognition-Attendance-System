# 🎯 Face Recognition Attendance System (Web-Based)

## 📌 Overview

This project is a **Face Recognition Attendance System** built using Python that automatically detects and recognizes faces through a webcam and records attendance in real-time.

The system also includes a **web-based interface** to view attendance records, making it more interactive and user-friendly.

---

## 🚀 Features

* 📷 Real-time face detection using webcam
* 🧠 Face recognition using encoded facial data
* 📝 Automatic attendance marking
* ⏱️ Timestamp-based attendance logging
* 🌐 Web interface for viewing attendance records
* ⚡ Optimized and modular code structure
* 🔁 Prevents duplicate attendance entries

---

## 🛠️ Technologies Used

* Python
* OpenCV
* face_recognition
* NumPy
* Flask *(or mention your web framework if different)*

---

## ⚙️ Installation

```bash id="install1"
git clone https://github.com/your-username/Face-Recognition-Attendance-System.git
cd Face-Recognition-Attendance-System
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run the face recognition system:

```bash id="run1"
python main.py
```

### Run the web interface:

```bash id="run2"
python app.py
```

---

## 📁 Project Structure

```id="structure1"
Face-Recognition-Attendance-System/
│── images/                # Dataset of known faces
│── main.py                # Face recognition and attendance logic
│── app.py                 # Web application
│── attendance.csv         # Attendance records
│── face_encodings.pkl     # Stored face encodings
│── requirements.txt
│── README.md
```

---

## 🧠 How It Works

1. The system captures live video using a webcam
2. Faces are detected and encoded
3. Encodings are matched with stored data
4. Recognized users are marked present
5. Attendance is stored with timestamps
6. Records can be viewed via the web interface

---

## 🚀 Enhancements & Improvements

* Removed unnecessary modules to simplify workflow
* Added web-based interface for attendance viewing
* Improved code structure and readability
* Optimized attendance recording process

---

## 🔮 Future Improvements

* Add user authentication system
* Integrate database (MySQL / MongoDB)
* Improve recognition accuracy using deep learning models

---

## 👨‍💻 Author

Pranav Hakhu

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
