import cv2
import numpy as np

# Read grayscale image
img = cv2.imread("image.jpg", 0)

# Quantize to 16 levels
levels = 16
quantized = (img // (256 // levels)) * (256 // levels)

cv2.imshow("Original Image", img)
cv2.imshow("Quantized Image", quantized)

cv2.waitKey(0)
cv2.destroyAllWindows()