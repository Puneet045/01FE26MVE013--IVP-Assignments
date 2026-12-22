import cv2

# Read the image
img = cv2.imread('input.jpg')

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Convert grayscale to binary (threshold = 127)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Display results
cv2.imshow('Original Image', img)
cv2.imshow('Grayscale Image', gray)
cv2.imshow('Binary Image', binary)

cv2.waitKey(0)
cv2.destroyAllWindows()