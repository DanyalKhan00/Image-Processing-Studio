
import cv2

import numpy as np
# 1. Gaussian Blur
def gaussian_blur(img):

    # Apply Gaussian Blur
    blurred = cv2.GaussianBlur(
        img,
        (5, 5),
        0
    )

    # Display blurred image
    cv2.imshow("Gaussian Blur", blurred)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return blurred


# 2. Median Blur
def median_blur(img):

    # Apply Median Blur
    blurred = cv2.medianBlur(img, 5)

    # Display blurred image
    cv2.imshow("Median Blur", blurred)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return blurred


# 3. Average Blur
def average_blur(img):

    # Apply Average Blur
    blurred = cv2.blur(img, (5, 5))

    # Display blurred image
    cv2.imshow("Average Blur", blurred)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return blurred
# 4. Sharpening Filter
def sharpen_image(img):

    # Define sharpening kernel
    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])

    # Apply sharpening
    sharpened = cv2.filter2D(img, -1, kernel)

    # Display sharpened image
    cv2.imshow("Sharpened Image", sharpened)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return sharpened
