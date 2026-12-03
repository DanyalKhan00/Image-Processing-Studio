
import cv2


# 1. Convert image to grayscale
def convert_to_grayscale(img):

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Grayscale Image", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return gray


# 2. Resize image
def resize_image(img, width, height):

    resized = cv2.resize(img, (width, height))

    cv2.imshow("Resized Image", resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return resized


# 3. Crop image
def crop_image(img, y1, y2, x1, x2):

    cropped = img[y1:y2, x1:x2]

    cv2.imshow("Cropped Image", cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return cropped


# 4. Rotate image
def rotate_image(img):

    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    cv2.imshow("Rotated Image", rotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return rotated


# 5. Flip image
def flip_image(img, direction):

    flipped = cv2.flip(img, direction)

    cv2.imshow("Flipped Image", flipped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return flipped


# 6. Save processed image
def save_image(img, filename):

    path = "outputs/" + filename

    success = cv2.imwrite(path, img)

    if success:
        print("Image saved successfully:", path)
    else:
        print("Error: Image could not be saved.")
