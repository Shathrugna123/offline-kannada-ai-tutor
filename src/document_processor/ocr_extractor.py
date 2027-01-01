import pymupdf
import pytesseract

from pathlib import Path
from PIL import Image
from io import BytesIO


def extract_text_with_ocr(pdf_path, pages_to_process=None):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are allowed.")

    pages = []

    try:
        with pymupdf.open(pdf_path) as document:

            if document.page_count == 0:
                raise ValueError("PDF contains no pages.")

            selected_pages = (
                pages_to_process
                if pages_to_process is not None
                else range(1, document.page_count + 1)
            )

            for page_number in selected_pages:

                if page_number < 1 or page_number > document.page_count:
                    raise ValueError(f"Invalid page number: {page_number}")

                page = document[page_number - 1]

                pixmap = page.get_pixmap(
                    matrix=pymupdf.Matrix(2, 2),
                    alpha=False
                )

                image = Image.open(
                    BytesIO(pixmap.tobytes("png"))
                )

                text = pytesseract.image_to_string(
                    image,
                    lang="kan"
                )

                pages.append({
                    "page": page_number,
                    "text": text.strip(),
                    "extraction_method": "ocr",
                    "needs_review": True
                })

                print(f"OCR completed: page {page_number} (review required)")

    except pytesseract.TesseractNotFoundError:
        raise RuntimeError(
            "Tesseract OCR is not installed or not available in PATH."
        )

    except pytesseract.TesseractError as error:
        raise RuntimeError(f"Tesseract OCR failed: {error}") from error

    return pages
