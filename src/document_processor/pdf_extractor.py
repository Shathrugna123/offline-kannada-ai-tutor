import pymupdf
from pathlib import Path


def extract_text_from_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    # 1. Check whether file exists
    if not pdf_path.exists():
        raise FileNotFoundError("PDF file does not exist.")

    # 2. Check file extension
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are allowed.")

    # 3. Check empty file
    if pdf_path.stat().st_size == 0:
        raise ValueError("PDF file is empty.")

    # 4. Open and validate PDF
    try:
        document = pymupdf.open(pdf_path)

    except Exception as error:
        raise ValueError("Invalid or corrupted PDF file.") from error

    pages = []

    try:

        # 5. Check whether PDF has pages
        if document.page_count == 0:
            raise ValueError("PDF contains no pages.")

        for page_number, page in enumerate(document, start=1):

            text = page.get_text()

            pages.append({
                "page": page_number,
                "text": text
            })

        # 6. Check whether text can be extracted
        extracted_text = "".join(
            page["text"] for page in pages
        )

        if not extracted_text.strip():
            raise ValueError(
                "No extractable text found. This may be a scanned PDF."
            )

    finally:
        document.close()

    return pages
