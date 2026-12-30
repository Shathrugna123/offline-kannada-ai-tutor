import argparse
from pathlib import Path

from src.document_processor.pdf_extractor import extract_text_from_pdf
from src.document_processor.text_cleaner import clean_text
from src.document_processor.chunker import chunk_text
from src.document_processor.save_processed_data import save_chunks


def process_textbook(pdf_path, output_path=None):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file.")

    if output_path is None:
        output_path = (
            Path("data/processed/chunks")
            / f"{pdf_path.stem}_chunks.json"
        )

    pages = extract_text_from_pdf(pdf_path)

    all_chunks = []

    for page_data in pages:

        cleaned_text = clean_text(page_data["text"])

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
                "book_name": pdf_path.stem,
                "page": page_data["page"],
                "chapter": None,
                "class": None,
                "subject": None,
                "text": chunk
            })

    save_chunks(all_chunks, str(output_path))

    print("\nTextbook processed successfully!")
    print("Book:", pdf_path.name)
    print("Total pages:", len(pages))
    print("Total chunks:", len(all_chunks))
    print("Output:", output_path)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Process any Kannada textbook PDF"
    )

    parser.add_argument("pdf_path", help="Path to textbook PDF")

    parser.add_argument(
        "--output",
        help="Optional output JSON path"
    )

    args = parser.parse_args()

    process_textbook(args.pdf_path, args.output)
