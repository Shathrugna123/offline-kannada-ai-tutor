from src.embeddings.semantic_search import semantic_search
from src.rag.prompt_template import create_prompt
from src.rag.llm_client import generate_answer


def retrieve_context(question, top_k=3):
    return semantic_search(question, top_k=top_k)


def build_context(chunks):
    context_parts = []

    for chunk in chunks:
        context_parts.append(
            f"Chapter: {chunk['chapter']}\n"
            f"Page: {chunk['page']}\n"
            f"Content: {chunk['text']}"
        )

    return "\n\n".join(context_parts)


def ask_tutor(question):

    # Step 1: Retrieve textbook information
    chunks = retrieve_context(question, top_k=3)

    if not chunks:
        return {
            "answer": "ಪಠ್ಯಪುಸ್ತಕದಲ್ಲಿ ಸಂಬಂಧಿತ ಮಾಹಿತಿ ಸಿಗಲಿಲ್ಲ.",
            "sources": []
        }

    # Step 2: Build textbook context
    context = build_context(chunks)

    # Step 3: Create Kannada prompt
    prompt = create_prompt(question, context)

    # Step 4: Generate answer using local LLM
    answer = generate_answer(prompt)

    if not answer:
        return {
            "answer": "ಈಗ ಉತ್ತರವನ್ನು ರಚಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ.",
            "sources": []
        }

    # Step 5: Collect textbook references
    sources = []

    for chunk in chunks:
        source = {
            "chapter": chunk["chapter"],
            "page": chunk["page"]
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = "ಮೋಡಗಳು ಹೇಗೆ ರೂಪುಗೊಳ್ಳುತ್ತವೆ?"

    result = ask_tutor(question)

    print("\n========== STUDENT QUESTION ==========")
    print(question)

    print("\n========== TUTOR ANSWER ==========")
    print(result["answer"])

    print("\n========== TEXTBOOK REFERENCES ==========")

    for source in result["sources"]:
        print("Chapter:", source["chapter"])
        print("Page:", source["page"])

