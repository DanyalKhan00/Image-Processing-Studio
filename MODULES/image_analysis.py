import cv2
import numpy as np
import os

# 1. Display Image Information
def image_information(img):

    # Get image dimensions
    height, width = img.shape[:2]

    # Get number of channels
    if len(img.shape) == 2:
        channels = 1
    else:
        channels = img.shape[2]

    # Calculate total pixels
    total_pixels = height * width

    # Display information
    print("\n========== IMAGE INFORMATION ==========")

    print("Image Width:", width)
    print("Image Height:", height)
    print("Image Channels:", channels)
    print("Total Pixels:", total_pixels)
    print("Image Data Type:", img.dtype)
    print("Image Shape:", img.shape)
    print("Minimum Pixel Value:", np.min(img))
    print("Maximum Pixel Value:", np.max(img))

    print("=======================================")

    import os


# 2. Display Image File Size
def image_file_size(image_path):

    # Get file size in bytes
    size_bytes = os.path.getsize(image_path)

    # Convert bytes into KB
    size_kb = size_bytes / 1024

    # Convert KB into MB
    size_mb = size_kb / 1024

    print("\n========== IMAGE FILE SIZE ==========")

    print("File Size in Bytes:", size_bytes)
    print("File Size in KB:", round(size_kb, 2))
    print("File Size in MB:", round(size_mb, 2))

    print("=====================================")

    # 3. Average Brightness Analysis
def average_brightness(img):

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Calculate average brightness
    brightness = np.mean(gray)

    print("\n========== BRIGHTNESS ANALYSIS ==========")

    print("Average Brightness:", round(brightness, 2))

    print("=========================================")

    return brightness


    # 4. Contrast Analysis
def contrast_analysis(img):

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Calculate standard deviation
    contrast = np.std(gray)

    print("\n========== CONTRAST ANALYSIS ==========")

    print("Image Contrast:", round(contrast, 2))

    print("=======================================")

    return contrast

# 5. Color Channel Analysis
def color_channel_analysis(img):

    # Split image into BGR channels
    blue, green, red = cv2.split(img)

    # Calculate average intensity
    blue_mean = np.mean(blue)
    green_mean = np.mean(green)
    red_mean = np.mean(red)

    print("\n========== COLOR CHANNEL ANALYSIS ==========")

    print("Average Blue Intensity:", round(blue_mean, 2))
    print("Average Green Intensity:", round(green_mean, 2))
    print("Average Red Intensity:", round(red_mean, 2))

    print("============================================")