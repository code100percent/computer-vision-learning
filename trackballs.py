import cv2
print(cv2.__version__)

xPos = 100
yPos = 100
def xtrackbarCallback(x):
    global xPos
    xPos = x
def ytrackbarCallback(y):
    global yPos
    yPos = y
width=640
height=360
cam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT,height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC,cv2.VideoWriter_fourcc(*'MJPG'))

cv2.namedWindow('myTrackbars')
cv2.moveWindow('myTrackbars', 700, 0)
cv2.maketrackbar('xPos', 'myTrackbars', 0, 1000, xtrackbarCallback)
cv2.maketrackbar('yPos', 'myTrackbars', 0, 1000, ytrackbarCallback)

while True:
    ignore,  frame = cam.read()
    cv2.circle(frame, (xPos, yPos), 20, (0, 255, 0), -1)
    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam',0,0)
    if cv2.waitKey(1) & 0xff ==ord('q'):
        break
cam.release()