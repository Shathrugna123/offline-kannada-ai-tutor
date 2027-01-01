import pymupdf
from pathlib import Path

from src.document_processor.nudi_converter import convert_nudi_pdf
from src.document_processor.ocr_extractor import extract_text_with_ocr


def extract_text_from_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError("PDF file does not exist.")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are allowed.")

    if pdf_path.stat().st_size == 0:
        raise ValueError("PDF file is empty.")

    try:
        with pymupdf.open(pdf_path) as document:

            if document.page_count == 0:
                raise ValueError("PDF contains no pages.")

            page_count = document.page_count

            pages = [
                {
                    "page": page.number + 1,
                    "text": page.get_text(),
                    "extraction_method": "digital",
                    "needs_review": False
                }
                for page in document
            ]

            nudi_fonts = ("Nudi01e", "Nudi27k")

            is_nudi_pdf = any(
                font_name in font[3]
                for page in document
                for font in page.get_fonts(full=True)
                for font_name in nudi_fonts
            )

    except ValueError:
        raise
    except Exception as error:
        raise ValueError(
            "Invalid or corrupted PDF file."
        ) from error

    # Handle legacy Nudi Kannada PDFs
    if is_nudi_pdf:

        result = convert_nudi_pdf(pdf_path)
        converted_pages = result["text"].split("\f")

        if len(converted_pages) != page_count:
            raise ValueError(
                f"Page count mismatch: PDF has {page_count} pages, "
                f"Kannadi returned {len(converted_pages)} pages."
            )

        pages = [
            {
                "page": index + 1,
                "text": page_text.strip(),
                "extraction_method": "nudi_unicode",
                "needs_review": bool(result["report"])
            }
            for index, page_text in enumerate(converted_pages)
        ]

        print("Nudi Kannada encoding detected.")
        print("Kannadi Unicode conversion completed.")

        if result["report"]:
            print("Conversion issues detected. Check the report.")

        return pages

    print("Standard digital PDF detected.")

    # Find pages without extractable text
    pages_needing_ocr = [
        page["page"]
        for page in pages
        if not page["text"].strip()
    ]

    if pages_needing_ocr:

        print("Scanned pages detected.")
        print("Pages requiring OCR:", pages_needing_ocr)

        ocr_pages = extract_text_with_ocr(
            pdf_path,
            pages_to_process=pages_needing_ocr
        )

        ocr_results = {
            page["page"]: page
            for page in ocr_pages
        }

        for page in pages:
            if page["page"] in ocr_results:
                ocr_page = ocr_results[page["page"]]
                page["text"] = ocr_page["text"]
                page["extraction_method"] = ocr_page["extraction_method"]
                page["needs_review"] = ocr_page["needs_review"]

        print("OCR processing completed.")

    if not any(page["text"].strip() for page in pages):
        raise ValueError("No usable text could be extracted from the PDF.")

    return pages
