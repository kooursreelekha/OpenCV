import cv2

import numpy as np

img=cv2.imread("fruits.png")

img_resize=cv2.resize(img,(230,230))

cv2.imshow("resize",img_resize)

img_flip=cv2.flip(img,-1)

cv2.imshow("flip",img_flip)

cv2.waitKey(0)