from src.document_processor.pdf_extractor import extract_text_from_pdf
from src.document_processor.text_cleaner import clean_text
from src.document_processor.chunker import chunk_text


pdf_path = "data/textbooks/kannada_science_sample_water_cycle.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages:

    cleaned_text = clean_text(page["text"])

    chunks = chunk_text(cleaned_text)

    print(f"\nPage: {page['page']}")
    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {index}:")
        print(chunk)