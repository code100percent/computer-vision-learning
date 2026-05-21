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
upperLeft=(470,10)
lowerRight=(620,60)
RectColor=(0,255,0)
RectWidth=2
fontH=1
fontC=(0,0,255)
fontW=2
textpos=(484,45)
rowStart=150
rowEnd=250
colStart=120
colEnd=360
x_vel=2
y_vel=2
fpsFILT = 30
previous_epoch_time = time.time() + 1
while True:
    diffrence = time.time()-previous_epoch_time 
    frame_rate = 1/diffrence
    fpsFILT=fpsFILT*0.8 + frame_rate*0.2
    previous_epoch_time=time.time()
    ignore,  frame = cam.read()
    framegray= cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    FRAME_GRAY = cv2.cvtColor(framegray,cv2.COLOR_GRAY2BGR)
    if rowStart==0 or rowEnd == height:
        y_vel = - y_vel
    if colStart == 0 or colEnd==width:
        x_vel = - x_vel
    rowStart+=y_vel 
    rowEnd+=y_vel
    colStart+=x_vel
    colEnd+=x_vel
    frameROI=FRAME_GRAY[rowStart:rowEnd,colStart:colEnd]
    frameROI[:,:]=frame[rowStart:rowEnd,colStart:colEnd]
    cv2.rectangle(FRAME_GRAY,upperLeft,lowerRight,RectColor,RectWidth)
    cv2.putText(FRAME_GRAY,str(int(fpsFILT))+' fps',textpos,cv2.FONT_HERSHEY_DUPLEX,fontH,fontC,fontW)
    cv2.imshow('my WEBcam', FRAME_GRAY)
    cv2.moveWindow('my WEBcam',550,0)
    if cv2.waitKey(1) & 0xff ==ord('q'):
        break
cam.release()