import cv2
import time
print(cv2.__version__)
width=640
height=360
evt =0  
def mouseCallback(event,xpos,ypos,flags,params):
    global evt
    global mouse_click_pos
    if event == cv2.EVENT_LBUTTONDOWN:
        print('mouse left pressed!')
        evt = event 
        mouse_click_pos = (xpos,ypos)

    if event == cv2.EVENT_LBUTTONUP:
        print('mouse left released!')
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
fpsFILT = 30
previous_epoch_time = time.time() + 1
cv2.namedWindow('my WEBcam')
cv2.setMouseCallback('my WEBcam',mouseCallback)
while True:
    diffrence = time.time()-previous_epoch_time 
    frame_rate = 1/diffrence
    fpsFILT=fpsFILT*0.8 + frame_rate*0.2
    previous_epoch_time=time.time()
    ignore,  frame = cam.read()
    cv2.rectangle(frame,upperLeft,lowerRight,RectColor,RectWidth)
    cv2.putText(frame,str(int(fpsFILT))+' fps',textpos,cv2.FONT_HERSHEY_DUPLEX,fontH,fontC,fontW)
    if evt == 1 :
        cv2.circle(frame,mouse_click_pos,25,(255,0,0),2)
    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam',550,0)
    if cv2.waitKey(1) & 0xff ==ord('q'):
        break
cam.release()