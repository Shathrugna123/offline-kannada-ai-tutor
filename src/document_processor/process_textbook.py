import argparse
from pathlib import Path

from src.document_processor.pdf_extractor import extract_text_from_pdf
from src.document_processor.text_cleaner import clean_text
from src.document_processor.chunker import chunk_text
from src.document_processor.save_processed_data import save_chunks


def process_textbook(
    pdf_path,
    output_path="data/processed/active_book_chunks.json",
    book_name=None,
    book_class=None,
    subject=None
):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file.")

    if book_name is None:
        book_name = pdf_path.stem

    pages = extract_text_from_pdf(pdf_path)

    all_chunks = []

    for page_data in pages:

        cleaned_text = clean_text(page_data["text"])

        if not cleaned_text:
            continue

        chunks = chunk_text(
            cleaned_text,
            chunk_size=100,
            overlap=20
        )

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "chunk_id": (
                    f"{pdf_path.stem}_page_"
                    f"{page_data['page']}_chunk_{index + 1}"
                ),
                "book_name": book_name,
                "page": page_data["page"],
                "chapter": None,
                "class": book_class,
                "subject": subject,
                "text": chunk,
                "extraction_method": page_data.get(
                    "extraction_method", "unknown"
                ),
                "needs_review": page_data.get(
                    "needs_review", False
                )
            })

    if not all_chunks:
        raise ValueError("No usable text chunks were generated.")

    save_chunks(all_chunks, str(output_path))

    review_count = sum(
        1 for chunk in all_chunks if chunk["needs_review"]
    )

    print("\n========== TEXTBOOK PROCESSING ==========")
    print("Book:", book_name)
    print("Class:", book_class)
    print("Subject:", subject)
    print("Total pages:", len(pages))
    print("Total chunks:", len(all_chunks))
    print("Chunks needing review:", review_count)
    print("Output:", output_path)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Process one active Kannada textbook"
    )

    parser.add_argument("pdf_path")
    parser.add_argument("--output", default="data/processed/active_book_chunks.json")
    parser.add_argument("--book-name")
    parser.add_argument("--class-name")
    parser.add_argument("--subject")

    args = parser.parse_args()

    process_textbook(
        args.pdf_path,
        args.output,
        args.book_name,
        args.class_name,
        args.subject
    )
