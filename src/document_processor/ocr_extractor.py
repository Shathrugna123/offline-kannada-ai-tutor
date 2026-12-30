import pymupdf
import pytesseract

from PIL import Image
from io import BytesIO


def extract_text_with_ocr(pdf_path):

    document = pymupdf.open(pdf_path)

    pages = []

    try:
        for page_number, page in enumerate(document, start=1):

            pixmap = page.get_pixmap(
                matrix=pymupdf.Matrix(2, 2),
                alpha=False
            )

            image = Image.open(
                BytesIO(pixmap.tobytes("png"))
            )

            text = pytesseract.image_to_string(
                image,
                lang="kan+eng"
            )

            pages.append({
                "page": page_number,
                "text": text
            })

    finally:
        document.close()

    return pages


