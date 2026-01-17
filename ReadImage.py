import cv2
import numpy as np

#read img
img=cv2.imread("fruits.png")

print(img.shape)

# show an img
cv2.imshow("image",img)

cv2.waitKey(0)



