import cv2
import time
print(cv2.__version__)
width=640
height=360
cam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT,height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC,cv2.VideoWriter_fourcc(*'MJPG'))
upperLeft=(450,20)
lowerRight=(600,100)
RectColor=(0,255,0)
RectWidth=2
fontH=1
fontC=(0,0,255)
fontW=1
counter = 0
textpos=(460,40)
previous_epoch_time=time.time()
print(previous_epoch_time)
frame_rate = 0
while True:
    ignore,  frame = cam.read()
    cv2.rectangle(frame,upperLeft,lowerRight,RectColor,RectWidth)
    cv2.putText(frame,str(frame_rate),textpos,cv2.FONT_HERSHEY_DUPLEX,fontH,fontC,fontW)
    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam',550,0)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
    counter+=1
    if time.time()-previous_epoch_time > 1:
        previous_epoch_time= time.time()
        frame_rate=counter
        counter=0
cam.release()