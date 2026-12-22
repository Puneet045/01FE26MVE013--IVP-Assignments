import cv2

# Read the image
img = cv2.imread('input.jpg')

# Convert to negative
negative = 255 - img

# Display results
cv2.imshow('Original Image', img)
cv2.imshow('Negative Image', negative)

cv2.waitKey(0)
cv2.destroyAllWindows()