import cv2
import numpy as np

image = cv2.imread("./Images/Image-1.jpeg")

(h, w) = image.shape[:2]

matrix = cv2.getRotationMatrix2D((w//2, h//2), 45, 1)

rotated = cv2.warpAffine(image, matrix, (w, h))

flipped = cv2.flip(image, 1)
bright = cv2.convertScaleAbs(image, alpha=1, beta=50)

contrast = cv2.convertScaleAbs(image, alpha=1.5, beta=0)

blur = cv2.GaussianBlur(image, (11,11), 0)

noise = np.random.randint(0,50,image.shape,dtype='uint8')

noisy = cv2.add(image, noise)

cv2.imwrite("rotated.jpg", rotated)
cv2.imwrite("flipped.jpg", flipped)
cv2.imwrite("bright.jpg", bright)
cv2.imwrite("contrast.jpg", contrast)
cv2.imwrite("blur.jpg", blur)
cv2.imwrite("noisy.jpg", noisy)

cv2.imshow("Original", image)
cv2.imshow("Rotated", rotated)
cv2.imshow("Flipped", flipped)
cv2.imshow("Bright", bright)
cv2.imshow("Contrast", contrast)
cv2.imshow("Blur", blur)
cv2.imshow("Noisy", noisy)

cv2.waitKey(0)
cv2.destroyAllWindows()