import cv2

image = cv2.imread("./Images/images (2).jpeg")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, mask = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
c = max(contours, key=cv2.contourArea)
x, y, w, h = cv2.boundingRect(c)

roi = image[y:y+h, x:x+w]

cv2.imwrite("fruit_roi.jpg", roi)

cv2.rectangle(image, (x,y), (x+w,y+h), (0,255,0), 2)

cv2.imshow("Original", image)
cv2.imshow("ROI", roi)

cv2.waitKey(0)
cv2.destroyAllWindows()