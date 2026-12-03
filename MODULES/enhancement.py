
import cv2
import numpy as np


# 1. Adjust brightness
def adjust_brightness(img, value):

    bright = cv2.convertScaleAbs(
        img,
        alpha=1,
        beta=value
    )

    cv2.imshow("Brightness Adjustment", bright)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return bright


# 2. Adjust contrast
def adjust_contrast(img, value):

    contrast = cv2.convertScaleAbs(
        img,
        alpha=value,
        beta=0
    )

    cv2.imshow("Contrast Adjustment", contrast)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return contrast


# 3. Histogram equalization
def histogram_equalization(img):

    # Convert BGR image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply histogram equalization
    equalized = cv2.equalizeHist(gray)

    cv2.imshow("Histogram Equalization", equalized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return equalized
