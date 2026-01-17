import cv2
import numpy as np
img=np.zeros((512,512,3),np.uint8)
cv2.rectangle(img,pt1=(200,200),pt2=(300,300),color=(255,0,0),thickness=-1)
cv2.circle(img,center=(455,455),radius=45,color=(0,0,255),thickness=-1)
cv2.line(img,pt1=(125,125),pt2=(500,500),color=(0,255,0),thickness=5)
cv2.imshow("Image",img)
cv2.waitKey(0)