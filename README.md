# 🧾 SmartDoc Analyst

> **From Pixels to Data:** An AI-powered Optical Character Recognition (OCR) pipeline that extracts structured financial data from unstructured receipt images.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green?style=for-the-badge&logo=opencv)
![Tesseract](https://img.shields.io/badge/Tesseract-OCR-yellow?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas)

**SmartDoc Analyst** is a robust data engineering tool designed to automate the digitization of physical receipts. It leverages Computer Vision to clean noisy real-world images, Tesseract OCR to recognize text, and advanced Regex parsing to mine critical fields (Vendor, Date, Total Amount) into a structured JSON format.

---

## 🎯 Key Features

* **🖼️ Advanced Vision Pipeline:** Utilizes OpenCV for **upscaling**, **Gaussian blurring**, **Otsu's Thresholding**, and **Morphological Erosion** to make faint text readable.
* **🧠 Intelligent Parsing Engine:** Extracts **Total Amounts ($)** and **Dates** using heuristic Regex patterns, capable of ignoring OCR noise (e.g., misreading `$` as `S` or `5`).
* **🏭 Batch Processing:** Automated pipeline (`main.py`) that processes hundreds of images in seconds.
* **📊 Financial Analytics:** Includes a visualization module (`visualize.py`) to generate spending trend graphs using Matplotlib.

---

## 🏗️ Architecture

```mermaid
graph LR
    A[Raw Image] --> B(Preprocessing / OpenCV)
    B --> C{OCR Engine / Tesseract}
    C --> D[Raw Text Data]
    D --> E(Regex Parser)
    E --> F[Structured JSON]

```

---

## 🛠️ Technology Stack

| Component | Technology | Role |
| --- | --- | --- |
| **Language** | Python 3.12 | Core Logic |
| **Vision** | OpenCV (`cv2`) | Image Cleaning & Thresholding |
| **OCR Engine** | Tesseract 5 | LSTM Neural Network for Text Recognition |
| **Wrapper** | `pytesseract` | Python binding for Tesseract |
| **Data Mining** | `re` (Regex) | Pattern Matching & Extraction |
| **Analytics** | Pandas | Data Structuring & Cleaning |
| **Visualization** | Matplotlib | Generating Financial Charts |

---

## 🚀 Installation & Setup

### 1. Prerequisites

* **Python 3.10+**
* **Poetry** (Dependency Manager)
* **Tesseract-OCR Engine** (System Level Installation)
* [Windows Installer](https://www.google.com/search?q=https://github.com/UB-Mannheim/tesseract/wiki)
* *Important:* During installation, ensure you check the **"Additional Language Data"** (English & Turkish).



### 2. Clone & Install

```bash
git clone [https://github.com/YOUR_USERNAME/SmartDocAnalyst.git](https://github.com/YOUR_USERNAME/SmartDocAnalyst.git)
cd SmartDocAnalyst
poetry install

```

### 3. Configure Tesseract Path

Open `main.py` and ensure the path points to your Tesseract installation:

```python
# main.py
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

```

---

## 💡 Usage

### 1. Prepare Data

Place your receipt images (`.jpg`, `.png`) inside the `dataset/` folder.

### 2. Run Batch Processor

Launch the main engine to process all images.

```bash
poetry run python main.py

```

> **Output:** The script will generate a `results.json` file containing the extracted data.

### 3. Visualize Results

Generate a spending timeline graph.

```bash
poetry run python visualize.py

```

> **Output:** Opens a window displaying the "Spending Analysis Over Time" chart.

---

## 📊 Sample Data Output

**Input:** A noisy, crumpled receipt image.

**Output (`results.json`):**

```json
[
    {
        "filename": "receipt_042.jpg",
        "status": "success",
        "data": {
            "vendor": "WALLMART SUPERCENTER",
            "date": "15/04/2024",
            "total": 145.20
        },
        "error": null
    }
]

```

---

## 📁 Project Structure

```
SmartDocAnalyst/
├── 📂 dataset/            # Input images (JPG/PNG)
├── 📂 src/
│   ├── 📄 parser.py       # Regex logic for extraction
│   └── 📄 preprocessor.py # OpenCV vision logic
├── 📄 main.py             # Batch processing entry point
├── 📄 visualize.py        # Graph generation tool
├── 📄 results.json        # Structured output (Generated)
├── 📄 pyproject.toml      # Dependencies (Poetry)
└── 📄 README.md           # Documentation

```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">
<strong>Built with ☕ and Python by Berat Polat</strong>
</div>