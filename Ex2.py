import cv2
import numpy as np

image = cv2.imread("./Images/Images-2.jpeg")

target_size = 640

h, w = image.shape[:2]

scale = target_size / max(h, w)
resized1 = cv2.resize(image, (640,640))
new_w = int(w * scale)
new_h = int(h * scale)
resized = cv2.resize(image, (new_w, new_h))

cv2.imwrite("distorted_resize.jpg", resized1)
cv2.imwrite("aspect_ratio_resize.jpg", resized)

cv2.imshow("Made with the Clear ratio ", resized1)

cv2.imshow("Output", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()