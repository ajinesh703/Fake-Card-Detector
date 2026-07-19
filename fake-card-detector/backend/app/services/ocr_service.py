import re
import pytesseract
from PIL import Image

NUMBER_PATTERN = re.compile(r"(?:\d[ -]*){13,19}")


def extract_card_number(image_path: str):
    """returns (raw_ocr_text, digits_or_None)"""
    try:
        img = Image.open(image_path)
        raw_text = pytesseract.image_to_string(img)
    except Exception:
        return "", None

    match = NUMBER_PATTERN.search(raw_text)
    if not match:
        return raw_text.strip(), None

    digits = re.sub(r"\D", "", match.group())
    if 13 <= len(digits) <= 19:
        return raw_text.strip(), digits

    return raw_text.strip(), None
