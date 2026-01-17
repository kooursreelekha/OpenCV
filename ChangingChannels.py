import cv2

import numpy as np

img=cv2.imread("fruits.png")

imgBlue=img[:,:,0]
imgGreen=img[:,:,1]
imgRed=img[:,:,2]

imgGrid=np.hstack((imgBlue,imgGreen,imgRed))


cv2.imshow("Original Image",imgGrid)

cv2.waitKey(0)
