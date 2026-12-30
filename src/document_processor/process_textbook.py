from src.document_processor.pdf_extractor import extract_text_from_pdf
from src.document_processor.text_cleaner import clean_text
from src.document_processor.chunker import chunk_text
from src.document_processor.save_processed_data import save_chunks


PDF_PATH = "data/textbooks/kannada_science_sample_water_cycle.pdf"
OUTPUT_PATH = "data/processed/water_cycle_chunks.json"


def process_textbook():

    pages = extract_text_from_pdf(PDF_PATH)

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
                "chunk_id": f"page_{page_data['page']}_chunk_{index + 1}",
                "page": page_data["page"],
                "chapter": page_data["chapter"],
                "class": page_data["class"],
                "subject": page_data["subject"],
                "text": chunk
            })

    save_chunks(all_chunks, OUTPUT_PATH)

    print("Total chunks:", len(all_chunks))


if __name__ == "__main__":
    process_textbook()