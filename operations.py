import cv2
import numpy as np

#Additon
image1 = cv2.imread("openCV\capAmerica.jpg")
image2 = cv2.imread("openCV\captainAmerica.jpg")
weightedImage = cv2.addWeighted(image1,0.5, image2, 0.5, 0.7)
cv2.imshow("Weighted Image", weightedImage)
cv2.waitKey(0)

#Subtraction
subtractedImage = cv2.subtract(image2, image1)
cv2.imshow("Subtracted Image", subtractedImage)
cv2.waitKey(0)

#Resize
image3 = cv2.imread("openCV/asteroid.png")
resizedImage = cv2.resize(image3, (3300, 2550))
cv2.imshow("Resized Image", resizedImage)
cv2.waitKey(0)

#Erosion - Trim corners(Corners are trimmed in erosion)
image = cv2.imread("openCV\ironMan.jpg", 1)
kernel = np.ones((2,2), np.uint8)
#Kernel is used for erosion as an input
image4 = cv2.erode(image, kernel)
cv2.imshow("Eroded Image", image4)
cv2.waitKey(0)
cv2.imwrite("openCV\ironManEroded.jpg", image4)

#Blurring An Image
gaussian = cv2.GaussianBlur(image, (7, 7), 0.7)
cv2.imwrite("openCV\ironManBlurred2.jpg", gaussian)
cv2.imshow("Blurred Image", gaussian)
cv2.waitKey(0)

median = cv2.medianBlur(image, 5)
cv2.imwrite("openCV\ironManBlurred3.jpg", median)
cv2.imshow("Blurred 2 Image", median)
cv2.waitKey(0)

bilateral = cv2.bilateralFilter(image, 7, 0,0)
cv2.imwrite("openCV\ironManBlurred3.jpg", bilateral)
cv2.imshow("Blurred 3 Image", bilateral)
cv2.waitKey(0)

border = cv2.copyMakeBorder(image, 20, 10, 5, 15, cv2.BORDER_CONSTANT, value=1)
cv2.imwrite("openCV\ironManBorder.jpg", border)
cv2.imshow("Border Image", border)
cv2.waitKey(0)