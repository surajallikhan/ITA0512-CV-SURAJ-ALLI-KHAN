import cv2
import numpy as np

img = cv2.imread("image.jpg")

# Add Gaussian noise
noise = np.random.normal(0, 25, img.shape).astype(np.uint8)
noisy = cv2.add(img, noise)

# Remove noise
denoised = cv2.GaussianBlur(noisy, (5, 5), 0)

cv2.imshow("Original", img)
cv2.imshow("Noisy", noisy)
cv2.imshow("Denoised", denoised)

cv2.waitKey(0)
cv2.destroyAllWindows()