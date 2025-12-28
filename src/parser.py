import re


def extract_receipt_data(ocr_text):
    """
    Parses OCR text to extract Vendor, Date, and Total Amount ($).
    """
    data = {
        "vendor": None,
        "date": None,
        "total": None
    }

    lines = ocr_text.split('\n')

    # 1. FIND VENDOR
    # Heuristic: The first non-numeric line with length > 3 is likely the vendor.
    for line in lines:
        clean_line = line.strip()
        if len(clean_line) > 3 and not any(char.isdigit() for char in clean_line):
            data["vendor"] = clean_line
            break

    # 2. FIND DATE 📅
    # Supports formats: DD/MM/YYYY, DD-MM-YY, MM/DD/YYYY
    date_pattern = r'\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}'
    date_match = re.search(date_pattern, ocr_text)
    if date_match:
        data["date"] = date_match.group(0)

    # 3. FIND TOTAL AMOUNT ($) 💰
    # Clean up noise: Remove '$', replace 's'/'S' with '.' (common OCR error)
    clean_text = ocr_text.replace('$', '').replace('s', '.').replace('S', '.')

    total_candidates = []

    # Priority Keywords for Total
    keyword_pattern = re.compile(r'(TOTAL|DUE|AMOUNT|BALANCE|PAYABLE)', re.IGNORECASE)
    price_pattern = re.compile(r'\d+\.\d{2}')

    for line in clean_text.split('\n'):
        if keyword_pattern.search(line):
            matches = price_pattern.findall(line)
            for m in matches:
                try:
                    total_candidates.append(float(m))
                except:
                    continue

    if total_candidates:
        data["total"] = max(total_candidates)
    else:
        # Fallback: Find the largest number in the entire text
        all_prices = price_pattern.findall(clean_text)
        float_prices = [float(p) for p in all_prices]
        if float_prices:
            data["total"] = max(float_prices)

    return data