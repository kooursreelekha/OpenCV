import cv2

img=cv2.imread("fruits.png")

gray_scale=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

cv2.imshow("Gray Scale Image",gray_scale)

cv2.waitKey(0)

print("Gray Scale Image Shape:",gray_scale.shape)

