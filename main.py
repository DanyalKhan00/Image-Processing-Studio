
import cv2

# ==========================================
# IMPORT MODULE FUNCTIONS
# ==========================================

from MODULES.basic_operations import (
    convert_to_grayscale,
    resize_image,
    crop_image,
    rotate_image,
    flip_image,
    save_image
)

from MODULES.enhancement import (
    adjust_brightness,
    adjust_contrast,
    histogram_equalization
)

from MODULES.histogram import (
    grayscale_histogram,
    color_histogram,
    compare_histograms,
    analyze_intensity
)

from MODULES.filter import (
    gaussian_blur,
    median_blur,
    average_blur,
    sharpen_image
)

from MODULES.segmentation import (
    binary_threshold,
    inverse_binary_threshold,
    adaptive_threshold,
    canny_edge_detection
)

from MODULES.image_analysis import (
    image_information,
    image_file_size,
    average_brightness,
    contrast_analysis,
    color_channel_analysis
)


# ==========================================
# PROJECT SETTINGS
# ==========================================

IMAGE_PATH = "IMAGES/lotaion.jpg"
SECOND_IMAGE_PATH = "IMAGES/second_images.jfif"


# ==========================================
# COMMON HELPER FUNCTIONS
# ==========================================

def load_image(image_path):

    img = cv2.imread(image_path)

    if img is None:
        print(f"Error: Could not load image: {image_path}")
        return None

    return img


def get_integer(prompt):

    try:
        return int(input(prompt))

    except ValueError:
        print("Error: Please enter a valid whole number.")
        return None


def get_float(prompt):

    try:
        return float(input(prompt))

    except ValueError:
        print("Error: Please enter a valid number.")
        return None


def apply_and_save(operation, img, filename, success_message):

    try:
        result = operation(img)

        if result is None:
            print("Error: Image processing could not be completed.")
            return

        save_image(result, filename)
        print(success_message)

    except (cv2.error, ValueError, OSError) as error:
        print(f"Processing error: {error}")


# ==========================================
# BASIC OPERATIONS MENU
# ==========================================

def basic_operations_menu():

    img = load_image(IMAGE_PATH)

    if img is None:
        return

    while True:

        print("\n========== BASIC OPERATIONS ==========")
        print("1. Convert to Grayscale")
        print("2. Resize Image")
        print("3. Crop Image")
        print("4. Rotate Image")
        print("5. Flip Image")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            apply_and_save(
                convert_to_grayscale,
                img,
                "grayscale.jpg",
                "Grayscale conversion completed!"
            )

        elif choice == "2":

            width = get_integer("Enter new width: ")

            if width is None:
                continue

            height = get_integer("Enter new height: ")

            if height is None:
                continue

            if width <= 0 or height <= 0:
                print("Width and height must be positive numbers.")
                continue

            if width > 4000 or height > 4000:
                print("Maximum width and height allowed are 4000 pixels.")
                continue

            apply_and_save(
                lambda image: resize_image(image, width, height),
                img,
                "resized_image.jpg",
                "Image resized successfully!"
            )

        elif choice == "3":

            y1 = get_integer("Enter starting Y coordinate: ")
            if y1 is None:
                continue

            y2 = get_integer("Enter ending Y coordinate: ")
            if y2 is None:
                continue

            x1 = get_integer("Enter starting X coordinate: ")
            if x1 is None:
                continue

            x2 = get_integer("Enter ending X coordinate: ")
            if x2 is None:
                continue

            height, width = img.shape[:2]

            if y1 < 0 or x1 < 0 or y2 > height or x2 > width:
                print("Error: Coordinates are outside the image boundaries!")
                continue

            if y1 >= y2 or x1 >= x2:
                print("Error: Ending coordinates must be greater than starting coordinates!")
                continue

            apply_and_save(
                lambda image: crop_image(image, y1, y2, x1, x2),
                img,
                "cropped_image.jpg",
                "Image cropped successfully!"
            )

        elif choice == "4":

            apply_and_save(
                rotate_image,
                img,
                "rotated_image.jpg",
                "Image rotated successfully!"
            )

        elif choice == "5":

            print("\n1. Horizontal Flip")
            print("2. Vertical Flip")
            print("3. Both Horizontal and Vertical")

            direction = get_integer("Select flip direction: ")

            if direction is None:
                continue

            if direction == 1:
                flip_code = 1
                filename = "horizontal_flip.jpg"

            elif direction == 2:
                flip_code = 0
                filename = "vertical_flip.jpg"

            elif direction == 3:
                flip_code = -1
                filename = "both_flip.jpg"

            else:
                print("Invalid flip choice!")
                continue

            apply_and_save(
                lambda image: flip_image(image, flip_code),
                img,
                filename,
                "Image flipped successfully!"
            )

        elif choice == "0":
            break

        else:
            print("Invalid choice! Please try again.")


# ==========================================
# IMAGE ENHANCEMENT MENU
# ==========================================

def image_enhancement_menu():

    img = load_image(IMAGE_PATH)

    if img is None:
        return

    while True:

        print("\n========== IMAGE ENHANCEMENT ==========")
        print("1. Adjust Brightness")
        print("2. Adjust Contrast")
        print("3. Histogram Equalization")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            value = get_integer("Enter brightness value (-100 to 100): ")

            if value is None:
                continue

            if not -100 <= value <= 100:
                print("Please enter a value between -100 and 100.")
                continue

            apply_and_save(
                lambda image: adjust_brightness(image, value),
                img,
                "brightness.jpg",
                "Brightness adjusted successfully!"
            )

        elif choice == "2":

            value = get_float("Enter contrast value (0.1 to 3.0): ")

            if value is None:
                continue

            if not 0.1 <= value <= 3.0:
                print("Please enter a contrast value between 0.1 and 3.0.")
                continue

            apply_and_save(
                lambda image: adjust_contrast(image, value),
                img,
                "contrast.jpg",
                "Contrast adjusted successfully!"
            )

        elif choice == "3":

            apply_and_save(
                histogram_equalization,
                img,
                "histogram_equalization.jpg",
                "Histogram equalization completed!"
            )

        elif choice == "0":
            break

        else:
            print("Invalid choice! Please try again.")


# ==========================================
# HISTOGRAM ANALYSIS MENU
# ==========================================

def histogram_analysis_menu():

    img = load_image(IMAGE_PATH)

    if img is None:
        return

    while True:

        print("\n========== HISTOGRAM ANALYSIS ==========")
        print("1. Grayscale Histogram")
        print("2. Color Histogram")
        print("3. Compare Histograms")
        print("4. Analyze Intensity")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                grayscale_histogram(img)

            elif choice == "2":

                color_histogram(img)

            elif choice == "3":

                img2 = load_image(SECOND_IMAGE_PATH)

                if img2 is not None:
                    compare_histograms(img, img2)

            elif choice == "4":

                analyze_intensity(img)

            elif choice == "0":
                break

            else:
                print("Invalid choice! Please try again.")

        except (cv2.error, ValueError, OSError) as error:
            print(f"Analysis error: {error}")


# ==========================================
# IMAGE FILTERING MENU
# ==========================================

def image_filtering_menu():

    img = load_image(IMAGE_PATH)

    if img is None:
        return

    while True:

        print("\n========== IMAGE FILTERING ==========")
        print("1. Gaussian Blur")
        print("2. Median Blur")
        print("3. Average Blur")
        print("4. Sharpen Image")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            apply_and_save(
                gaussian_blur,
                img,
                "gaussian_blur.jpg",
                "Gaussian blur applied successfully!"
            )

        elif choice == "2":

            apply_and_save(
                median_blur,
                img,
                "median_blur.jpg",
                "Median blur applied successfully!"
            )

        elif choice == "3":

            apply_and_save(
                average_blur,
                img,
                "average_blur.jpg",
                "Average blur applied successfully!"
            )

        elif choice == "4":

            apply_and_save(
                sharpen_image,
                img,
                "sharpened_image.jpg",
                "Image sharpened successfully!"
            )

        elif choice == "0":
            break

        else:
            print("Invalid choice! Please try again.")


# ==========================================
# IMAGE SEGMENTATION MENU
# ==========================================

def image_segmentation_menu():

    img = load_image(IMAGE_PATH)

    if img is None:
        return

    while True:

        print("\n========== IMAGE SEGMENTATION ==========")
        print("1. Binary Thresholding")
        print("2. Inverse Binary Thresholding")
        print("3. Adaptive Thresholding")
        print("4. Canny Edge Detection")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            apply_and_save(
                binary_threshold,
                img,
                "binary_threshold.jpg",
                "Binary thresholding applied successfully!"
            )

        elif choice == "2":

            apply_and_save(
                inverse_binary_threshold,
                img,
                "inverse_threshold.jpg",
                "Inverse thresholding applied successfully!"
            )

        elif choice == "3":

            apply_and_save(
                adaptive_threshold,
                img,
                "adaptive_threshold.jpg",
                "Adaptive thresholding applied successfully!"
            )

        elif choice == "4":

            apply_and_save(
                canny_edge_detection,
                img,
                "canny_edges.jpg",
                "Canny edge detection applied successfully!"
            )

        elif choice == "0":
            break

        else:
            print("Invalid choice! Please try again.")


# ==========================================
# IMAGE ANALYSIS MENU
# ==========================================

def image_analysis_menu():

    img = load_image(IMAGE_PATH)

    if img is None:
        return

    while True:

        print("\n========== IMAGE ANALYSIS ==========")
        print("1. Image Information")
        print("2. Image File Size")
        print("3. Average Brightness")
        print("4. Contrast Analysis")
        print("5. Color Channel Analysis")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                image_information(img)

            elif choice == "2":

                image_file_size(IMAGE_PATH)

            elif choice == "3":

                average_brightness(img)

            elif choice == "4":

                contrast_analysis(img)

            elif choice == "5":

                color_channel_analysis(img)

            elif choice == "0":
                break

            else:
                print("Invalid choice! Please try again.")

        except (cv2.error, ValueError, OSError) as error:
            print(f"Analysis error: {error}")


# ==========================================
# MAIN MENU
# ==========================================

def main_menu():

    while True:

        print("\n========================================")
        print("        IMAGE PROCESSING STUDIO")
        print("========================================")

        print("1. Basic Operations")
        print("2. Image Enhancement")
        print("3. Histogram Analysis")
        print("4. Image Filtering")
        print("5. Image Segmentation")
        print("6. Image Analysis")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            basic_operations_menu()

        elif choice == "2":

            image_enhancement_menu()

        elif choice == "3":

            histogram_analysis_menu()

        elif choice == "4":

            image_filtering_menu()

        elif choice == "5":

            image_segmentation_menu()

        elif choice == "6":

            image_analysis_menu()

        elif choice == "0":

            print("\nThank you for using Image Processing Studio!")
            break

        else:

            print("Invalid choice! Please try again.")


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    main_menu()
