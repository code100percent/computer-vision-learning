import cv2
import mediapipe as mp
import numpy as np
from collections import deque
from scipy.signal import medfilt

mp_face_mesh = mp.solutions.face_mesh

# More comprehensive landmark indices for eyes
LEFT_EYE_IDX = [
    33,   # left corner
    246,  # upper lid outer
    161,  # upper lid middle
    160,  # upper lid inner
    158,  # upper inner corner
    133,  # right corner
    153,  # lower inner corner
    144,  # lower lid inner
    145,  # lower lid middle
    163   # lower lid outer
]

RIGHT_EYE_IDX = [
    263,  # left corner
    466,  # upper lid outer
    388,  # upper lid middle
    387,  # upper lid inner
    385,  # upper inner corner
    362,  # right corner
    380,  # lower inner corner
    373,  # lower lid inner
    374,  # lower lid middle
    386   # lower lid outer
]

def eye_openness_ratio(landmarks, eye_idx, image_w, image_h):
    pts = [(landmarks[i].x * image_w, landmarks[i].y * image_h) for i in eye_idx]
    
    # Get all upper and lower lid points
    upper_pts = np.array([pts[1], pts[2], pts[3], pts[4]])  # upper lid points
    lower_pts = np.array([pts[6], pts[7], pts[8], pts[9]])  # lower lid points
    
    # Calculate the average vertical distance between upper and lower lids
    vert_dists = []
    for i in range(4):
        vert_dists.append(np.linalg.norm(upper_pts[i] - lower_pts[i]))
    vert = np.mean(vert_dists)
    
    # Calculate horizontal eye width
    left = np.array(pts[0])    # leftmost point
    right = np.array(pts[5])   # rightmost point
    hor = np.linalg.norm(left - right)
    
    if hor == 0:
        return 0.0
        
    # Calculate EAR (Eye Aspect Ratio)
    return float(vert / hor)

def detect_blinks_from_video(video_path, sample_fps=30, close_thresh=0.23, consec_frames=2):
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    step = max(1, int(round(fps / sample_fps)))
    blink_count = 0
    eye_closed = False
    frame_idx = 0
    openness_history = deque(maxlen=60)  # Increased history for better adaptation
    closed_frames = 0
    blink_ongoing = False
    
    # Variables for adaptive thresholding
    calibration_frames = 30
    baseline_openness = None

    with mp_face_mesh.FaceMesh(static_image_mode=False, max_num_faces=1,
                              refine_landmarks=True, min_detection_confidence=0.5) as fm:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            if frame_idx % step != 0:
                frame_idx += 1
                continue
                
            h, w = frame.shape[:2]
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            res = fm.process(rgb)
            
            if res.multi_face_landmarks:
                lm = res.multi_face_landmarks[0].landmark
                left_ratio = eye_openness_ratio(lm, LEFT_EYE_IDX, w, h)
                right_ratio = eye_openness_ratio(lm, RIGHT_EYE_IDX, w, h)
                openness = (left_ratio + right_ratio) / 2.0
                openness_history.append(openness)
                
                # Calculate adaptive threshold after initial calibration
                if len(openness_history) >= calibration_frames and baseline_openness is None:
                    baseline_openness = np.mean(list(openness_history)[:-5])  # Exclude recent frames
                    close_thresh = baseline_openness * 0.65  # Adaptive threshold
                
                if baseline_openness is not None:
                    # Apply median filter to reduce noise
                    if len(openness_history) >= 5:
                        filtered_openness = medfilt(np.array(list(openness_history))[-5:], 3)[-1]
                    else:
                        filtered_openness = openness
                        
                    # Blink detection with consecutive frames check
                    if filtered_openness < close_thresh:
                        closed_frames += 1
                        if closed_frames >= consec_frames and not blink_ongoing:
                            blink_count += 1
                            blink_ongoing = True
                    else:
                        closed_frames = 0
                        if blink_ongoing:
                            blink_ongoing = False
                            
            frame_idx += 1
    cap.release()
    return {"blink_count": blink_count, "avg_openness": float(np.mean(openness_history)) if openness_history else 0.0}


if __name__ == '__main__':
    video_file = "data_set_image.mp4"  # specify your video file here
    result = detect_blinks_from_video(video_file, sample_fps=10, close_thresh=0.20)
    print(f"Detected blinks: {result['blink_count']}, Average eye openness ratio: {result['avg_openness']:.3f}")
