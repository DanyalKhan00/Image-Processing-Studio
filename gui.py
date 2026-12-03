
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import cv2
import base64

from MODULES.basic_operations import (
    convert_to_grayscale, resize_image, crop_image,
    rotate_image, flip_image
)
from MODULES.enhancement import (
    adjust_brightness, adjust_contrast,
    histogram_equalization
)
from MODULES.histogram import (
    grayscale_histogram, color_histogram,
    compare_histograms, analyze_intensity
)
from MODULES.filter import (
    gaussian_blur, median_blur, average_blur,
    sharpen_image
)
from MODULES.segmentation import (
    binary_threshold, inverse_binary_threshold,
    adaptive_threshold, canny_edge_detection
)
from MODULES.image_analysis import (
    image_information, image_file_size,
    average_brightness, contrast_analysis,
    color_channel_analysis
)


class ImageProcessingStudio:

    BG = "#101827"
    SIDEBAR = "#172337"
    PANEL = "#1d2b40"
    CARD = "#24344b"
    BLUE = "#3987f7"
    TEXT = "#f1f5f9"
    MUTED = "#9aabc0"
    GREEN = "#20b981"

    def __init__(self, root):

        self.root = root
        self.root.title("Image Processing Studio")
        self.root.geometry("1350x820")
        self.root.minsize(1050, 700)
        self.root.configure(bg=self.BG)

        self.original_image = None
        self.processed_image = None
        self.image_path = None

        self.original_photo = None
        self.processed_photo = None

        self.selected_category = "Basic Operations"

        self.operations = {
            "Basic Operations": [
                "Grayscale", "Resize", "Crop", "Rotate", "Flip"
            ],
            "Image Enhancement": [
                "Brightness", "Contrast", "Histogram Equalization"
            ],
            "Histogram Analysis": [
                "Grayscale Histogram", "Color Histogram",
                "Compare Histograms", "Intensity Analysis"
            ],
            "Image Filtering": [
                "Gaussian Blur", "Median Blur",
                "Average Blur", "Sharpen"
            ],
            "Image Segmentation": [
                "Binary Threshold", "Inverse Binary Threshold",
                "Adaptive Threshold", "Canny Edge Detection"
            ],
            "Image Analysis": [
                "Image Information", "File Size",
                "Average Brightness", "Contrast Analysis",
                "Color Channel Analysis"
            ]
        }

        self.category_buttons = []
        self.operation_buttons = []

        self.create_interface()
        self.show_category(self.selected_category)

    # ---------------- INTERFACE ----------------

    def create_interface(self):

        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        # TOP BAR

        header = tk.Frame(self.root, bg=self.SIDEBAR, height=75)
        header.grid(row=0, column=0, columnspan=2, sticky="ew")
        header.grid_propagate(False)
        header.grid_columnconfigure(0, weight=1)

        tk.Label(
            header,
            text="IMAGE PROCESSING STUDIO",
            font=("Segoe UI", 19, "bold"),
            bg=self.SIDEBAR,
            fg=self.TEXT
        ).grid(row=0, column=0, padx=25, sticky="w")

        tk.Label(
            header,
            text="Computer Vision Workspace",
            font=("Segoe UI", 10),
            bg=self.SIDEBAR,
            fg=self.MUTED
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            header,
            text="＋ Upload Image",
            command=self.upload_image,
            bg=self.BLUE,
            fg="white",
            activebackground="#246bd0",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=9,
            cursor="hand2"
        ).grid(row=0, column=2, padx=8)

        tk.Button(
            header,
            text="↓ Save Image",
            command=self.save_image,
            bg=self.GREEN,
            fg="white",
            activebackground="#15976a",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=9,
            cursor="hand2"
        ).grid(row=0, column=3, padx=(5, 22))

        # LEFT SIDEBAR

        self.sidebar = tk.Frame(
            self.root,
            bg=self.SIDEBAR,
            width=255
        )
        self.sidebar.grid(row=1, column=0, sticky="ns")
        self.sidebar.grid_propagate(False)

        tk.Label(
            self.sidebar,
            text="WORKSPACE",
            font=("Segoe UI", 9, "bold"),
            bg=self.SIDEBAR,
            fg=self.MUTED
        ).pack(anchor="w", padx=22, pady=(25, 12))

        categories = [
            ("▣", "Basic Operations"),
            ("✦", "Image Enhancement"),
            ("▥", "Histogram Analysis"),
            ("◈", "Image Filtering"),
            ("⌁", "Image Segmentation"),
            ("◉", "Image Analysis")
        ]

        for symbol, category in categories:

            button = tk.Button(
                self.sidebar,
                text=f"   {symbol}    {category}",
                command=lambda c=category: self.show_category(c),
                font=("Segoe UI", 10),
                bg=self.SIDEBAR,
                fg=self.TEXT,
                activebackground=self.CARD,
                activeforeground="white",
                anchor="w",
                relief="flat",
                padx=12,
                pady=13,
                cursor="hand2"
            )

            button.pack(fill="x", padx=12, pady=3)
            self.category_buttons.append((category, button))

        tk.Frame(
            self.sidebar,
            bg="#34445b",
            height=1
        ).pack(fill="x", padx=20, pady=25)

        tk.Label(
            self.sidebar,
            text="PROJECT",
            font=("Segoe UI", 9, "bold"),
            bg=self.SIDEBAR,
            fg=self.MUTED
        ).pack(anchor="w", padx=22, pady=8)

        tk.Label(
            self.sidebar,
            text="OpenCV  •  NumPy\nPython  •  Matplotlib",
            font=("Segoe UI", 10),
            bg=self.SIDEBAR,
            fg=self.MUTED,
            justify="left"
        ).pack(anchor="w", padx=25)

        # MAIN WORKSPACE

        self.workspace = tk.Frame(
            self.root,
            bg=self.BG
        )
        self.workspace.grid(
            row=1, column=1,
            sticky="nsew",
            padx=22,
            pady=20
        )

        self.workspace.grid_columnconfigure(0, weight=1)
        self.workspace.grid_columnconfigure(1, weight=1)
        self.workspace.grid_rowconfigure(2, weight=1)

        # PAGE HEADING

        self.heading = tk.Label(
            self.workspace,
            text="Basic Operations",
            font=("Segoe UI", 20, "bold"),
            bg=self.BG,
            fg=self.TEXT
        )
        self.heading.grid(
            row=0, column=0,
            sticky="w", pady=(0, 5)
        )

        tk.Label(
            self.workspace,
            text="Upload an image and choose an operation to get started.",
            font=("Segoe UI", 10),
            bg=self.BG,
            fg=self.MUTED
        ).grid(
            row=1, column=0,
            columnspan=2,
            sticky="w", pady=(0, 18)
        )

        # IMAGE PREVIEW CARDS

        self.original_card = self.create_preview_card(
            self.workspace,
            "ORIGINAL IMAGE",
            "Upload an image to begin"
        )

        self.original_card.grid(
            row=2, column=0,
            sticky="nsew", padx=(0, 10)
        )

        self.processed_card = self.create_preview_card(
            self.workspace,
            "PROCESSED IMAGE",
            "Your result will appear here"
        )

        self.processed_card.grid(
            row=2, column=1,
            sticky="nsew", padx=(10, 0)
        )

        # OPERATIONS PANEL

        self.operation_panel = tk.Frame(
            self.workspace,
            bg=self.PANEL,
            padx=18,
            pady=15
        )

        self.operation_panel.grid(
            row=3, column=0,
            columnspan=2,
            sticky="ew", pady=(18, 0)
        )

        self.operation_panel.grid_columnconfigure(0, weight=1)

        tk.Label(
            self.operation_panel,
            text="AVAILABLE OPERATIONS",
            font=("Segoe UI", 10, "bold"),
            bg=self.PANEL,
            fg=self.TEXT
        ).pack(anchor="w", pady=(0, 10))

        self.operations_frame = tk.Frame(
            self.operation_panel,
            bg=self.PANEL
        )
        self.operations_frame.pack(fill="x")

        # STATUS BAR

        self.status = tk.Label(
            self.root,
            text="● Ready     Upload an image to get started",
            font=("Segoe UI", 9),
            bg="#0b1220",
            fg=self.GREEN,
            anchor="w",
            padx=20,
            pady=10
        )

        self.status.grid(
            row=2, column=0,
            columnspan=2,
            sticky="ew"
        )

    def create_preview_card(self, parent, title, message):

        card = tk.Frame(
            parent,
            bg=self.PANEL,
            padx=12,
            pady=12
        )

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 10, "bold"),
            bg=self.PANEL,
            fg=self.TEXT
        ).pack(anchor="w", pady=(0, 10))

        image_area = tk.Frame(
            card,
            bg="#111b2b"
        )
        image_area.pack(fill="both", expand=True)

        label = tk.Label(
            image_area,
            text=message,
            font=("Segoe UI", 11),
            bg="#111b2b",
            fg=self.MUTED
        )

        label.pack(fill="both", expand=True)

        card.image_label = label

        return card

    # ---------------- CATEGORY SELECTION ----------------

    def show_category(self, category):

        self.selected_category = category
        self.heading.configure(text=category)

        for name, button in self.category_buttons:

            if name == category:
                button.configure(bg=self.BLUE, fg="white")
            else:
                button.configure(bg=self.SIDEBAR, fg=self.TEXT)

        for widget in self.operations_frame.winfo_children():
            widget.destroy()

        self.operation_buttons = []

        for operation in self.operations[category]:

            button = tk.Button(
                self.operations_frame,
                text=operation,
                command=lambda op=operation: self.apply_operation(op),
                bg=self.CARD,
                fg=self.TEXT,
                activebackground=self.BLUE,
                activeforeground="white",
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                padx=13,
                pady=10,
                cursor="hand2"
            )

            button.pack(side="left", padx=5, pady=5)
            self.operation_buttons.append(button)

    # ---------------- IMAGE DISPLAY ----------------

    def display_image(self, image, label):

        height, width = image.shape[:2]

        scale = min(500 / width, 350 / height, 1)

        new_width = max(1, int(width * scale))
        new_height = max(1, int(height * scale))

        resized = cv2.resize(
            image,
            (new_width, new_height)
        )

        if len(resized.shape) == 2:

            display = cv2.cvtColor(
                resized,
                cv2.COLOR_GRAY2RGB
            )

        else:

            display = cv2.cvtColor(
                resized,
                cv2.COLOR_BGR2RGB
            )

        success, encoded = cv2.imencode(".png", display)

        if not success:
            raise ValueError("Unable to display image.")

        data = base64.b64encode(encoded.tobytes())

        photo = tk.PhotoImage(data=data)

        label.configure(image=photo, text="")
        label.image = photo

        return photo

    # ---------------- UPLOAD IMAGE ----------------

    def upload_image(self):

        path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp *.jfif"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        image = cv2.imread(path)

        if image is None:
            messagebox.showerror("Error", "Unable to open image.")
            return

        self.original_image = image
        self.processed_image = None
        self.image_path = path

        self.original_photo = self.display_image(
            image,
            self.original_card.image_label
        )

        self.processed_card.image_label.configure(
            image="",
            text="Your result will appear here"
        )

        self.processed_photo = None

        self.status.configure(
            text="● Image uploaded successfully",
            fg=self.GREEN
        )

    # ---------------- PROCESSING ----------------

    def apply_operation(self, operation):

        if self.original_image is None:

            messagebox.showwarning(
                "No Image",
                "Please upload an image first."
            )
            return

        img = self.original_image.copy()
        result = None

        try:

            # BASIC OPERATIONS

            if operation == "Grayscale":
                result = convert_to_grayscale(img)

            elif operation == "Resize":

                width = simpledialog.askinteger(
                    "Resize", "Enter width:",
                    minvalue=1, maxvalue=4000
                )

                if width is None:
                    return

                height = simpledialog.askinteger(
                    "Resize", "Enter height:",
                    minvalue=1, maxvalue=4000
                )

                if height is None:
                    return

                result = resize_image(img, width, height)

            elif operation == "Crop":

                y1 = simpledialog.askinteger("Crop", "Starting Y:")
                if y1 is None:
                    return

                y2 = simpledialog.askinteger("Crop", "Ending Y:")
                if y2 is None:
                    return

                x1 = simpledialog.askinteger("Crop", "Starting X:")
                if x1 is None:
                    return

                x2 = simpledialog.askinteger("Crop", "Ending X:")
                if x2 is None:
                    return

                if not (
                    0 <= y1 < y2 <= img.shape[0]
                    and 0 <= x1 < x2 <= img.shape[1]
                ):
                    messagebox.showerror(
                        "Invalid Crop",
                        "Coordinates are outside the image."
                    )
                    return

                result = crop_image(img, y1, y2, x1, x2)

            elif operation == "Rotate":
                result = rotate_image(img)

            elif operation == "Flip":

                direction = simpledialog.askinteger(
                    "Flip",
                    "1 = Horizontal\n0 = Vertical\n-1 = Both"
                )

                if direction is None:
                    return

                if direction not in [-1, 0, 1]:
                    messagebox.showerror(
                        "Invalid Direction",
                        "Choose -1, 0, or 1."
                    )
                    return

                result = flip_image(img, direction)

            # ENHANCEMENT

            elif operation == "Brightness":

                value = simpledialog.askinteger(
                    "Brightness",
                    "Enter value (-100 to 100):",
                    minvalue=-100,
                    maxvalue=100
                )

                if value is None:
                    return

                result = adjust_brightness(img, value)

            elif operation == "Contrast":

                value = simpledialog.askfloat(
                    "Contrast",
                    "Enter value (0.1 to 3.0):",
                    minvalue=0.1,
                    maxvalue=3.0
                )

                if value is None:
                    return

                result = adjust_contrast(img, value)

            elif operation == "Histogram Equalization":
                result = histogram_equalization(img)

            # HISTOGRAM

            elif operation == "Grayscale Histogram":
                grayscale_histogram(img)

            elif operation == "Color Histogram":
                color_histogram(img)

            elif operation == "Compare Histograms":

                path = filedialog.askopenfilename(
                    title="Select Second Image",
                    filetypes=[
                        ("Images", "*.jpg *.jpeg *.png *.bmp *.jfif")
                    ]
                )

                if not path:
                    return

                second = cv2.imread(path)

                if second is None:
                    raise ValueError("Unable to open second image.")

                compare_histograms(img, second)

            elif operation == "Intensity Analysis":
                analyze_intensity(img)

            # FILTERING

            elif operation == "Gaussian Blur":
                result = gaussian_blur(img)

            elif operation == "Median Blur":
                result = median_blur(img)

            elif operation == "Average Blur":
                result = average_blur(img)

            elif operation == "Sharpen":
                result = sharpen_image(img)

            # SEGMENTATION

            elif operation == "Binary Threshold":
                result = binary_threshold(img)

            elif operation == "Inverse Binary Threshold":
                result = inverse_binary_threshold(img)

            elif operation == "Adaptive Threshold":
                result = adaptive_threshold(img)

            elif operation == "Canny Edge Detection":
                result = canny_edge_detection(img)

            # IMAGE ANALYSIS

            elif operation == "Image Information":
                image_information(img)

            elif operation == "File Size":
                image_file_size(self.image_path)

            elif operation == "Average Brightness":
                average_brightness(img)

            elif operation == "Contrast Analysis":
                contrast_analysis(img)

            elif operation == "Color Channel Analysis":
                color_channel_analysis(img)

            # DISPLAY PROCESSED RESULT

            if result is not None:

                if not hasattr(result, "shape") or result.size == 0:
                    raise ValueError("Invalid processed image.")

                self.processed_image = result

                self.processed_photo = self.display_image(
                    result,
                    self.processed_card.image_label
                )

            self.status.configure(
                text=f"● {operation} completed",
                fg=self.GREEN
            )

        except Exception as error:

            messagebox.showerror(
                "Processing Error",
                str(error)
            )

            self.status.configure(
                text="● Processing failed",
                fg="#ef6464"
            )

    # ---------------- SAVE IMAGE ----------------

    def save_image(self):

        if self.processed_image is None:

            messagebox.showwarning(
                "No Result",
                "Please process an image before saving."
            )
            return

        path = filedialog.asksaveasfilename(
            title="Save Processed Image",
            defaultextension=".jpg",
            filetypes=[
                ("JPEG", "*.jpg"),
                ("PNG", "*.png")
            ]
        )

        if not path:
            return

        success = cv2.imwrite(
            path,
            self.processed_image
        )

        if success:

            messagebox.showinfo(
                "Saved",
                "Image saved successfully!"
            )

            self.status.configure(
                text="● Image saved successfully",
                fg=self.GREEN
            )

        else:

            messagebox.showerror(
                "Error",
                "Unable to save image."
            )


if __name__ == "__main__":

    root = tk.Tk()

    app = ImageProcessingStudio(root)

    root.mainloop()
