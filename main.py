import os
import json
import time
import pytesseract
from src.preprocessor import preprocess_image
from src.parser import extract_receipt_data

# --- CONFIGURATION ---
# Update this path if Tesseract is installed elsewhere
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Folder containing the receipt images
INPUT_FOLDER = "dataset"
# File to save the structured JSON results
OUTPUT_FILE = "results.json"


def main():
    """
    Main execution function:
    1. Scans the 'dataset' folder.
    2. Processes each image (Preprocessing + OCR + Parsing).
    3. Saves the results to 'results.json'.
    """

    # 1. Validation
    if not os.path.exists(INPUT_FOLDER):
        print(f"❌ Error: Folder '{INPUT_FOLDER}' not found!")
        return

    # Filter only image files
    files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    total_files = len(files)

    print(f"🚀 Starting InsightFeed OCR Pipeline... Total Files: {total_files}")
    print("-" * 60)

    results = []
    success_count = 0
    start_time = time.time()

    # 2. Batch Processing Loop
    for index, filename in enumerate(files, 1):
        image_path = os.path.join(INPUT_FOLDER, filename)

        entry = {
            "filename": filename,
            "status": "failed",
            "data": None,
            "error": None
        }

        try:
            # Step A: Image Preprocessing (Vision)
            clean_img = preprocess_image(image_path)

            # Step B: Optical Character Recognition (OCR)
            # config='--psm 6' assumes a single uniform block of text (good for receipts)
            raw_text = pytesseract.image_to_string(clean_img, lang='eng+tur', config='--psm 6')

            # Step C: Data Parsing (Extraction)
            data = extract_receipt_data(raw_text)

            # Success Criteria: Did we find at least a Total Amount or a Date?
            if data['total'] or data['date']:
                entry["status"] = "success"
                entry["data"] = data
                success_count += 1

                # Format output for display
                total_display = f"${data['total']}" if data['total'] else "N/A"
                print(f"[{index}/{total_files}] ✅ {filename} -> {total_display} | {data['date']}")
            else:
                entry["status"] = "partial"
                entry["data"] = data
                print(f"[{index}/{total_files}] ⚠️ {filename} -> Data incomplete (No Date/Total found).")

        except Exception as e:
            entry["error"] = str(e)
            print(f"[{index}/{total_files}] ❌ {filename} -> Error: {e}")

        results.append(entry)

    # 3. Save Results
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=4)

    # 4. Final Report
    duration = time.time() - start_time
    success_rate = (success_count / total_files) * 100 if total_files > 0 else 0

    print("-" * 60)
    print(f"🏁 PROCESSING COMPLETE!")
    print(f"⏱️  Time Elapsed: {duration:.2f} seconds")
    print(f"📈 Success Rate: {success_count}/{total_files} ({success_rate:.1f}%)")
    print(f"💾 Structured data saved to '{OUTPUT_FILE}'")


if __name__ == "__main__":
    main()