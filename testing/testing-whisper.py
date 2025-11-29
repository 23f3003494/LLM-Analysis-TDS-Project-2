# test_ocr.py

from PIL import Image, ImageOps, ImageFilter
import pytesseract
from pathlib import Path

# If on Windows, set Tesseract path manually if needed:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_image(path: str):
    path = Path(path)

    if not path.exists():
        print("File NOT FOUND:", path)
        return

    try:
        img = Image.open(path)

        # Preprocessing (optional but helpful)
        img = img.convert("L")          # grayscale
        img = ImageOps.autocontrast(img)
        img = img.filter(ImageFilter.SHARPEN)

        # OCR
        text = pytesseract.image_to_string(img, lang="eng")
        text = text.strip()

        print("\n=== OCR RESULT ===")
        print(text)

    except Exception as e:
        print("ERROR:", e)


# ---------- CHANGE THIS -----------
test_image_path = r"./testocr.png"
# ----------------------------------

ocr_image(test_image_path)


