from src.embeddings.semantic_search import semantic_search

questions = [
    "ನೀರಿನ ಆವಿಯಾಗುವಿಕೆ ಹೇಗೆ ನಡೆಯುತ್ತದೆ?",
    "ಮೋಡಗಳು ಹೇಗೆ ರೂಪುಗೊಳ್ಳುತ್ತವೆ?",
    "ಮಳೆ ಹೇಗೆ ಉಂಟಾಗುತ್ತದೆ?",
    "ನೀರಿನ ಚಕ್ರ ಎಂದರೇನು?"
]

for question in questions:

    print("\n================================")
    print("Question:", question)
    print("================================")

    results = semantic_search(question, top_k=3)

    for result in results:

        print("\nChunk:", result["chunk_id"])
        print("Page:", result["page"])
        print("Similarity:", round(result["similarity"], 4))
        print("Retrieved Text:", result["text"])