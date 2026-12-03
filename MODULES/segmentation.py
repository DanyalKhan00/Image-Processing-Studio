import cv2


# 1. Binary Thresholding
def binary_threshold(img):

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply binary thresholding
    _, thresholded = cv2.threshold(
        gray, 127, 255, cv2.THRESH_BINARY
    )

    # Display result
    cv2.imshow("Binary Thresholding", thresholded)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return thresholded

# 2. Inverse Binary Thresholding
def inverse_binary_threshold(img):

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply inverse binary thresholding
    _, thresholded = cv2.threshold(
        gray, 127, 255, cv2.THRESH_BINARY_INV
    )

    # Display result
    cv2.imshow("Inverse Binary Thresholding", thresholded)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return thresholded


# 3. Adaptive Thresholding
def adaptive_threshold(img):

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply adaptive thresholding
    thresholded = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    # Display result
    cv2.imshow("Adaptive Thresholding", thresholded)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return thresholded


# 4. Canny Edge Detection
def canny_edge_detection(img):

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply Canny Edge Detection
    edges = cv2.Canny(gray, 100, 200)

    # Display result
    cv2.imshow("Canny Edge Detection", edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return edges