import cv2
import os

# Path to the input video
video_path = "tension_song.mp4"

# Directory to save frames
output_dir = "frames"
os.makedirs(output_dir, exist_ok=True)

# Open the video file
cap = cv2.VideoCapture(video_path)

frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break  # Exit loop when video ends

    # Save each frame as an image file
    frame_filename = os.path.join(output_dir, f"frame_{frame_count:05d}.jpg")
    cv2.imwrite(frame_filename, frame)
    frame_count += 1

cap.release()
print(f"✅ Extracted {frame_count} frames to '{output_dir}'")
