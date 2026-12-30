from src.document_processor.pdf_extractor import extract_text_from_pdf

pdf_path = "data/textbooks/kannada_science_sample_water_cycle.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages:

    print("\n-------------------------")
    print("Page:", page["page"])
    print("Chapter:", page["chapter"])
    print("Class:", page["class"])
    print("Subject:", page["subject"])
    print("-------------------------")