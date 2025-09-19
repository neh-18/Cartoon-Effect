import cv2
import numpy as np
num_down=2
num_bilateral=7
img_rgb=cv2.imread("neha2.jpg")
img_color=img_rgb
for _ in range(num_down):
    img_color=cv2.pyrDown(img_color)
for _ in range(num_bilateral):
    img_color=cv2.bilateralFilter(img_color,9,300,300)
for _ in range(num_down):
    img_color=cv2.pyrUp(img_color)
img_gray=cv2.cvtColor(img_rgb,cv2.COLOR_RGB2GRAY)
img_gray=cv2.medianBlur(img_gray,5)
img_edge=cv2.adaptiveThreshold(img_gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,blockSize=9,C=6)
img_edge=cv2.cvtColor(img_edge,cv2.COLOR_GRAY2RGB)
img_color=cv2.bilateralFilter(img_rgb,9,297,265)
img_cartoon=cv2.bitwise_and(img_color,img_edge)
cv2.imshow("Image",img_rgb)
cv2.imshow("Gray",img_gray)
cv2.imshow("edges",img_edge)
cv2.imshow("color",img_color)
cv2.imshow("Cartoon",img_cartoon)
cv2.waitKey(0)
cv2.destroyAllWindows()







