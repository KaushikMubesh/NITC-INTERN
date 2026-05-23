import cv2
import numpy as np

image = cv2.imread("./Images/Image-1.jpeg")

image = cv2.resize(image, (640,640))

flipped = cv2.flip(image, 1)

bright = cv2.convertScaleAbs(flipped, alpha=1, beta=40)

gaussian = cv2.GaussianBlur(bright, (11,11), 0)

gray = cv2.cvtColor(gaussian, cv2.COLOR_BGR2GRAY)

_, mask = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)

contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

c = max(contours, key=cv2.contourArea)

x, y, w, h = cv2.boundingRect(c)

roi = gaussian[y:y+h, x:x+w]

cv2.imwrite("final_roi.jpg", roi)


cv2.imshow("Original", image)
cv2.imshow("Augmented", flipped)
cv2.imshow("Filtered", flipped)
cv2.imshow("ROI", roi)

cv2.waitKey(0)
cv2.destroyAllWindows()