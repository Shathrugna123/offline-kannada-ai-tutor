from src.rag.rag_pipeline import retrieve_context


def build_context(question, top_k=3):
    chunks = retrieve_context(question, top_k)

    context_parts = []

    for chunk in chunks:
        context_parts.append(
            f"Chapter: {chunk['chapter']}\n"
            f"Page: {chunk['page']}\n"
            f"Content: {chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    return context


if __name__ == "__main__":
    question = "ನೀರಿನ ಆವಿಯಾಗುವಿಕೆ ಹೇಗೆ ನಡೆಯುತ್ತದೆ?"

    context = build_context(question)

    print("\n========== RETRIEVED TEXTBOOK CONTEXT ==========\n")
    print(context)
