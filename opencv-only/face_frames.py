import cv2
import os

# === Input video ===
video_path = "tension_song.mp4"

# === Output folder for faces ===
output_dir = "faces"
os.makedirs(output_dir, exist_ok=True)

# === Load Haar cascade face detector ===
faceCascade= cv2.CascadeClassifier('D:/dev/ai_lessons_opencv/haar/haarcascade_frontalface_default.xml')

# === Open video ===
cap = cv2.VideoCapture(video_path)
frame_count = 0
saved_faces = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]
        face_filename = os.path.join(output_dir, f"face_{frame_count}_{saved_faces}.jpg")
        cv2.imwrite(face_filename, face)
        saved_faces += 1

    frame_count += 1

cap.release()
print(f"✅ Extracted {saved_faces} faces from {frame_count} frames.")
