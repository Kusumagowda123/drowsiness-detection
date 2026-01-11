import cv2
import mediapipe as mp
import numpy as np
import time

print("PROGRAM STARTED")

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

def eye_aspect_ratio(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)

# 🔥 FORCE WINDOWS BACKEND
# Try multiple backends
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    cap = cv2.VideoCapture(0, cv2.CAP_MSMF)
if not cap.isOpened():
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
if not cap.isOpened():
    cap = cv2.VideoCapture(1, cv2.CAP_MSMF)

if not cap.isOpened():
    print("CAMERA FAILED TO OPEN AFTER ALL ATTEMPTS")
    exit()

print("CAMERA OPENED SUCCESSFULLY")


if not cap.isOpened():
    print("CAMERA FAILED TO OPEN")
    exit()

print("CAMERA OPENED SUCCESSFULLY")

cv2.namedWindow("Drowsiness Detection", cv2.WINDOW_NORMAL)

start_time = None
DROWSY_TIME = 2.5

while True:
    ret, frame = cap.read()
    if not ret:
        print("FRAME NOT RECEIVED")
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            h, w, _ = frame.shape
            left_eye = np.array([(int(face_landmarks.landmark[i].x * w),
                                  int(face_landmarks.landmark[i].y * h)) for i in LEFT_EYE])
            right_eye = np.array([(int(face_landmarks.landmark[i].x * w),
                                   int(face_landmarks.landmark[i].y * h)) for i in RIGHT_EYE])

            ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2

            if ear < 0.25:
                if start_time is None:
                    start_time = time.time()
                elif time.time() - start_time > DROWSY_TIME:
                    cv2.putText(frame, "DROWSINESS ALERT!", (60, 100),
                                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
            else:
                start_time = None

    cv2.imshow("Drowsiness Detection", frame)

    # 🔥 REQUIRED FOR WINDOW TO SHOW
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
