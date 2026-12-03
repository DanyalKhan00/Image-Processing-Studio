
import cv2
import matplotlib.pyplot as plt


# 1. Display grayscale image histogram
def grayscale_histogram(img):

    # Convert image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Calculate histogram
    hist = cv2.calcHist(
        [gray],
        [0],
        None,
        [256],
        [0, 256]
    )

    # Display histogram
    plt.figure(figsize=(8, 5))
    plt.plot(hist)

    plt.title("Grayscale Image Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")

    plt.xlim([0, 256])
    plt.grid()

    plt.show()

    return hist


# 2. Display RGB color histogram
def color_histogram(img):

    colors = ['b', 'g', 'r']
    channel_names = ['Blue', 'Green', 'Red']

    plt.figure(figsize=(10, 5))

    for i, color in enumerate(colors):

        hist = cv2.calcHist(
            [img],
            [i],
            None,
            [256],
            [0, 256]
        )

        plt.plot(hist, color=color, label=channel_names[i])

    plt.title("RGB Color Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")

    plt.xlim([0, 256])
    plt.legend()
    plt.grid()

    plt.show()


# 3. Compare two grayscale image histograms
def compare_histograms(img1, img2):

    # Convert both images into grayscale
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    # Calculate first histogram
    hist1 = cv2.calcHist(
        [gray1], [0], None, [256], [0, 256]
    )

    # Calculate second histogram
    hist2 = cv2.calcHist(
        [gray2], [0], None, [256], [0, 256]
    )

    # Display both histograms
    plt.figure(figsize=(10, 5))

    plt.plot(hist1, label="Original Image")
    plt.plot(hist2, label="Second Image")

    plt.title("Histogram Comparison")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")

    plt.xlim([0, 256])
    plt.legend()
    plt.grid()

    plt.show()

# 4. Analyze image intensity
def analyze_intensity(img):

    # Convert image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Calculate statistical values
    mean_value = gray.mean()
    min_value = gray.min()
    max_value = gray.max()
    std_value = gray.std()

    # Display results
    print("\nIMAGE INTENSITY ANALYSIS")
    print("------------------------")

    print("Mean Intensity:", mean_value)
    print("Minimum Intensity:", min_value)
    print("Maximum Intensity:", max_value)
    print("Standard Deviation:", std_value)

    return mean_value, min_value, max_value, std_value
