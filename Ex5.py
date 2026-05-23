import cv2

image = cv2.imread("./Images/images (2).jpeg")

image = cv2.resize(image, (640,640))

gaussian = cv2.GaussianBlur(image, (11,11), 0)

median = cv2.medianBlur(image, 11)

bilateral = cv2.bilateralFilter(image, 9, 75, 75)

cv2.imwrite("gaussian.jpg", gaussian)
cv2.imwrite("median.jpg", median)
cv2.imwrite("bilateral.jpg", bilateral)



image = cv2.resize(image, (300,300))
gaussian = cv2.resize(gaussian, (300,300))
median = cv2.resize(median, (300,300))
bilateral = cv2.resize(bilateral, (300,300))

cv2.imshow("Original", image)
cv2.imshow("Gaussian Filter", gaussian)
cv2.imshow("Median Filter", median)
cv2.imshow("Bilateral Filter", bilateral)

cv2.waitKey(0)
cv2.destroyAllWindows()