from src.document_processor.pdf_extractor import extract_text_from_pdf
from src.document_processor.text_cleaner import clean_text
from src.document_processor.chunker import chunk_text
from src.document_processor.save_processed_data import save_chunks


pdf_path = "data/textbooks/kannada_science_sample_water_cycle.pdf"

output_path = "data/processed/water_cycle_chunks.json"

pages = extract_text_from_pdf(pdf_path)

all_chunks = []

for page in pages:

    cleaned_text = clean_text(page["text"])

    chunks = chunk_text(cleaned_text)

    for index, chunk in enumerate(chunks, start=1):

        all_chunks.append({
            "chunk_id": f"page_{page['page']}_chunk_{index}",
            "page": page["page"],
            "chapter": page["chapter"],
            "class": page["class"],
            "subject": page["subject"],
            "text": chunk
        })


save_chunks(all_chunks, output_path)

print("Total chunks:", len(all_chunks))