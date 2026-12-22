import cv2

# Read the image directly in grayscale
gray = cv2.imread('input.jpg', cv2.IMREAD_GRAYSCALE)

# Convert to binary (threshold = 127)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Display result
cv2.imshow('Binary Image', binary)
cv2.waitKey(0)
cv2.destroyAllWindows()