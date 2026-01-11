import cv2

image1 = cv2.imread("openCV\ironMan.jpg")
image2 = cv2.imread("openCV\ironMan2.jpg")
resizedImage = cv2.resize(image2, (710, 444))
cv2.imshow("Resized Image", resizedImage)
cv2.waitKey(0)
cv2.imwrite("openCV\ironMan3.jpg", resizedImage)

image3 = cv2.imread("openCV\ironMan3.jpg")
addedImage = cv2.addWeighted(image1, 0.5, image3, 0.5, 0.7)
cv2.imshow("Added Image", addedImage)
cv2.waitKey(0)

subtractedImage = cv2.subtract(image3, image1)
cv2.imshow("Subtracted Image", subtractedImage)
cv2.waitKey(0) 

