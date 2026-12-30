SECTION_HEADINGS = [
    "ಆವಿಯಾಗುವಿಕೆ ()",
    "ಘನೀಕರಣ ()",
    "ಮಳೆ / ವರ್ಷಣ ()",
    "ನೀರು ಮತ್ತೆ ಸಂಗ್ರಹವಾಗುವುದು",
    "ಸರಳ ಉದಾಹರಣೆ",
    "ಮುಖ್ಯ ಪದಗಳು",
    "ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ",
    "ಚಟುವಟಿಕೆ",
    "ಉತ್ತರ ಸೂಚನೆಗಳು"
]


def chunk_text(text, chunk_size=150, overlap=30):

    lines = text.splitlines()

    sections = []
    current_section = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        heading_found = line in SECTION_HEADINGS

        if heading_found:

            if current_section:
                sections.append(" ".join(current_section))

            current_section = [line]

        else:
            current_section.append(line)

    if current_section:
        sections.append(" ".join(current_section))

    chunks = []

    for section in sections:

        words = section.split()
        start = 0

        while start < len(words):

            end = start + chunk_size
            chunk = " ".join(words[start:end])

            if chunk.strip():
                chunks.append(chunk)

            if end >= len(words):
                break

            start += chunk_size - overlap

    return chunks