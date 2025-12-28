import cv2
import numpy as np


def preprocess_image(image_path):
    """
    Applies Computer Vision techniques to clean and prepare the image for OCR.
    Steps: Upscaling -> Grayscale -> Otsu Thresholding -> Morphological Erosion.
    """
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("Image not found or invalid format!")

    # 1. Upscaling (Resizing) 🔍
    # Tesseract struggles with small text (low DPI).
    # Doubling the resolution (fx=2.0, fy=2.0) makes characters clearer.
    img = cv2.resize(img, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)

    # 2. Grayscale Conversion 🌑
    # Color adds unnecessary complexity. We convert to simple gray channel.
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. Thresholding (Otsu's Binarization) 🌗
    # Automatically finds the optimal threshold value to separate foreground (text)
    # from background, resulting in a clean Black & White image.
    ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # --- MORPHOLOGICAL OPERATIONS ---
    # 4. Erosion (Text Thickening) 💪
    # Receipt text is often faint or broken (dot-matrix printers).
    # Since the text is black and background is white, 'Erosion' eats away the white pixels,
    # effectively making the black characters thicker and connecting broken lines.
    kernel = np.ones((2, 2), np.uint8)
    processed_img = cv2.erode(thresh, kernel, iterations=1)
    # --------------------------------

    # Save the processed image for debugging (so you can see what the AI sees)
    cv2.imwrite("debug_processed.jpg", processed_img)

    return processed_img