import cv2 
print(cv2.__version__)
import numpy as np
color = 0
def col_invt(val1,val2):
    global color
    if color == val1:
        color = val2
    elif color == val2:
        color = val1 

screen_dim = 640
squares = int(input('no of sqaures : '))
square_dim = screen_dim//squares
while True:
    frame = np.zeros([screen_dim,screen_dim],dtype=np.uint8)
    for r in range(squares):
        for c in range(squares):
            r_lower = 0 + square_dim*r
            r_upper = square_dim + square_dim*r
            c_lower = 0 + square_dim*c
            c_upper = square_dim + square_dim*c 
            frame[r_lower:r_upper,c_lower:c_upper] = color
            print('pixel written')
            col_invt(val1=0,val2=255)
        col_invt(val1=0,val2=255)
    cv2.imshow('My window',frame)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break