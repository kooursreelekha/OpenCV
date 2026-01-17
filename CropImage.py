import cv2
import numpy as np

img=cv2.imread("fruits.png")

crop=False
ix=-1
iy=-1

def draw(event,x,y,flags,params):
    global ix,iy,crop
    if event==1:
        crop=True
        ix=x
        iy=y
    # elif event==0:
    #     if crop==True:
    #         cv2.rectangle(img,pt1=(ix,iy),pt2=(x,y),color=(0,0,0),thickness=3)
    elif event==4:
        fx=x
        fy=y
        crop=False
        cv2.rectangle(img,pt1=(ix,iy),pt2=(x,y),color=(0,0,0),thickness=1)
        cropped_img=img[iy:fy,ix:fx]
        cv2.imshow("crop",cropped_img)
        # cv2.imwrite("Your_cropimg",cropped_img)



cv2.namedWindow("window")
cv2.setMouseCallback("window",draw)



while True:
    cv2.imshow("window",img)
    if cv2.waitKey(1) & 0XFF==ord('x'):
        break



cv2.imshow("window",img)
cv2.waitKey(0)