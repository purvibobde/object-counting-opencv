import cv2
import numpy as np
import matplotlib.pyplot as plt
img=cv2.imread(r"C:\Users\GuestA\OneDrive\Desktop\AVI_Lab\Counting Of object\circle.png")
img=cv2.resize(img,(400,500))
#cv2.imshow("circle_image",img)
#cv2.waitKey(0)
graying=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#cv2.imshow("cirle_image",graying)
#cv2.waitKey(0)
blur=cv2.GaussianBlur(graying,(13,17),0)
#cv2.imshow("cirle_image",blur)
#cv2.waitKey(0)
canny=cv2.Canny(blur,30,150,3)
dilated=cv2.dilate(canny,(1,1),iterations=0)
#cv2.imshow("cirle_image",canny)
#cv2.waitKey(0)
(cnt, hierarchy) = cv2.findContours(dilated.copy(), cv2.RETR_EXTERNAL, 
cv2.CHAIN_APPROX_NONE)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
cv2.drawContours(rgb,cnt, -1, (0, 255, 0), 2)
print("No of circles:", len(cnt))
cv2.imshow("coins", rgb) 
cv2.waitKey(0)  # Wait for a key press to close the window
