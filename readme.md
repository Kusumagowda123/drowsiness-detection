# Drowsiness Detection System

A Python-based drowsiness detection system using **OpenCV** and **MediaPipe Face Mesh** to monitor eye closure in real time.

---

## 📌 Project Overview
This project detects driver or user drowsiness by analyzing eye landmarks from a webcam feed.  
If the eyes remain closed for a predefined duration, the system triggers a drowsiness alert.

---

## 🛠️ Technologies Used
- Python 3.9
- OpenCV
- MediaPipe
- NumPy

---

## ⚙️ How It Works
1. Webcam captures real-time video frames
2. MediaPipe Face Mesh extracts eye landmarks
3. Eye Aspect Ratio (EAR) is calculated
4. If EAR stays below a threshold for a certain time → drowsiness alert

---

## ▶️ How to Run
```bash
pip install -r requirements.txt
python drowsiness.py
