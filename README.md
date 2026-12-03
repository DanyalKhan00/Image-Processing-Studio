# Image Processing Studio

## 1. Project Introduction

Image Processing Studio is a Python-based image processing application developed using OpenCV, NumPy, Pandas, and Matplotlib.

It provides a menu-based interface that allows users to perform different image processing, enhancement, filtering, segmentation, and analysis operations.

The project is designed to demonstrate practical applications of Digital Image Processing using Python.

## 2. Project Features

The application contains six main modules:

### 1. Basic Operations
- Convert images to grayscale
- Resize images
- Crop images
- Rotate images
- Flip images
- Save processed images

### 2. Image Enhancement
- Brightness adjustment
- Contrast adjustment
- Histogram equalization

### 3. Histogram Analysis
- Grayscale histogram
- Color histogram
- Histogram comparison
- Image intensity analysis

### 4. Image Filtering
- Gaussian Blur
- Median Blur
- Average Blur
- Image Sharpening

### 5. Image Segmentation
- Binary Thresholding
- Inverse Binary Thresholding
- Adaptive Thresholding
- Canny Edge Detection

### 6. Image Analysis
- Image information
- Image file size
- Average brightness
- Contrast analysis
- Color channel analysis

## 3. Technologies Used

- Python
- OpenCV
- NumPy
- Pandas
- Matplotlib

## 4. Project Structure

```text
Image_Processing_Studios/
│
├── IMAGES/
├── MODULES/
│   ├── basic_operations.py
│   ├── enhancement.py
│   ├── filter.py
│   ├── histogram.py
│   ├── segmentation.py
│   └── image_analysis.py
│
├── outputs/
├── main.py
├── main_backup.py
├── requirements.txt
└── README.md
```

## 5. Installation

Open the Image Processing Studio project folder in VS Code.

Create a virtual environment:
```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## 6. How to Run

Run the following command in the terminal:

```bash
python main.py
```

Select an operation from the main menu and follow the instructions.

Processed images are saved in the `outputs` folder.

## 7. Project Purpose

The purpose of this project is to develop practical programming skills and understand the implementation of Digital Image Processing techniques using Python and OpenCV.

## 8. Author

Developed as a Python and Digital Image Processing learning project.