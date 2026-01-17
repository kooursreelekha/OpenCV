import cv2
import numpy as np

img=cv2.imread("fruits.png")

crop_img=img[0:200,0:200]

cv2.imshow("Original Image",crop_img)

# to save the img
cv2.imwrite("fruits_small.png",crop_img)


cv2.waitKey(0)
