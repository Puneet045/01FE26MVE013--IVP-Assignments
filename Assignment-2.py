import cv2
import numpy as np

# Read the image
img = cv2.imread('input.jpg')
h, w, _ = img.shape
mid_h, mid_w = h // 2, w // 2

# Create a copy to modify
result = img.copy()

# First quadrant (Top-Left): Red channel only (OpenCV uses BGR order)
result[0:mid_h, 0:mid_w, 0] = 0  # Zero out Blue
result[0:mid_h, 0:mid_w, 1] = 0  # Zero out Green

# Second quadrant (Top-Right): Green channel only
result[0:mid_h, mid_w:w, 0] = 0  # Zero out Blue
result[0:mid_h, mid_w:w, 2] = 0  # Zero out Red

# Third quadrant (Bottom-Left): Blue channel only
result[mid_h:h, 0:mid_w, 1] = 0  # Zero out Green
result[mid_h:h, 0:mid_w, 2] = 0  # Zero out Red

# Fourth quadrant (Bottom-Right): Left as Original

# Display result
cv2.imshow('Quadrant RGB and Original', result)
cv2.waitKey(0)
cv2.destroyAllWindows()