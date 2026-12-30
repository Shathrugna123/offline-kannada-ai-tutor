def clean_text(text):

    # Remove null characters
    text = text.replace("\x00", "")

    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        line = line.strip()
        line = " ".join(line.split())

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)