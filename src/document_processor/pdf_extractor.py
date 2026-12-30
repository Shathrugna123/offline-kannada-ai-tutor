import pymupdf


def extract_text_from_pdf(pdf_path):

    document = pymupdf.open(pdf_path)

    pages = []

    chapter = "ನೀರಿನ ಚಕ್ರ"
    class_name = "6ನೇ ತರಗತಿ"
    subject = "ವಿಜ್ಞಾನ"

    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        pages.append({
            "page": page_number,
            "chapter": chapter,
            "class": class_name,
            "subject": subject,
            "text": text
        })

    document.close()

    return pages