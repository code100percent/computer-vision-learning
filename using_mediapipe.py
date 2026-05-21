import cv2
print(cv2.__version__)
import mediapipe as mp
width=640
height=480
cam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT,height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC,cv2.VideoWriter_fourcc(*'MJPG'))

hands = mp.solution.hands.Hands(False,2,.5,.5)
myDraw=mp.solutions.drawing_utils

while True:
    ignore,  frame = cam.read()
    frameRGB=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    # results=hands.process(frameRGB)
    # if results.multi_hand_landmarks != None:
    #     for handLandMarks in results.multi_hand_landmarks:
    #         myDraw.draw_landmarks(frame,handLandMarks)
    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam',0,0)
    if cv2.waitKey(1) & 0xff ==ord('q'):
        break
cam.release()