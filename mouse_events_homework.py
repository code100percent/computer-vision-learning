import cv2
from time import sleep

Height=360
Width=640
cam = cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, Width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT,Height)
evt = 0 
def mouseEventsCallback(event,xpos,ypos,flags,params):
    global evt 
    global topLeft
    global bottomRight
    if event == cv2.EVENT_LBUTTONDOWN:
        evt = event
        topLeft = (xpos,ypos)
        print(evt)
    if event == cv2.EVENT_LBUTTONUP:
        evt = event
        bottomRight = (xpos,ypos)   
        print(evt)
    if event == cv2.EVENT_RBUTTONDOWN:
        evt = event
        print(evt)

cv2.namedWindow('my main frame')
cv2.setMouseCallback('my main frame',mouseEventsCallback)

while True:
    _ , frame = cam.read()
    
    if evt == 4 :
        ROI = frame[topLeft[1]:bottomRight[1],topLeft[0]:bottomRight[0]]
        RectColor = (0,255,255)
        RectWidth = 1
        cv2.rectangle(frame,topLeft,bottomRight,RectColor,RectWidth)
        cv2.imshow('roi window',ROI)
        cv2.moveWindow('roi window',680,100)
    if evt == 2:
        try : 
            cv2.destroyWindow('roi window')
        except:
            print('window does not exit !!!!!!!!!!!!!! ')
        evt = 0
    cv2.imshow('my main frame',frame)
    cv2.moveWindow('my main frame',0,0)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()
