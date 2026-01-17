import cv2 
import numpy as np

img=np.zeros((512,512,3),np.uint8)

def draw(event,x,y,flags,params):
    if event==1:
        cv2.circle(img,center=(x,y),radius=40,color=(0,255,0),thickness=-1)

cv2.namedWindow("window")
cv2.setMouseCallback("window",draw)


while True:
    cv2.imshow("window",img)
    if cv2.waitKey(1) & 0XFF==ord('x'):
        break


cv2.destoryAllWindows()