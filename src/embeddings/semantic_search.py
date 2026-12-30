import json
import numpy as np

from src.embeddings.embedding_model import load_embedding_model


def load_embedded_chunks():

    with open(
        "data/processed/embedded_chunks.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def semantic_search(question, top_k=2):

    model = load_embedding_model()

    chunks = load_embedded_chunks()

    query_embedding = model.encode(
        "query: " + question,
        normalize_embeddings=True
    )

    results = []

    for chunk in chunks:

        chunk_embedding = np.array(chunk["embedding"])

        similarity = np.dot(query_embedding, chunk_embedding)

        results.append({
            "chunk_id": chunk["chunk_id"],
            "page": chunk["page"],
            "chapter": chunk["chapter"],
            "text": chunk["text"],
            "similarity": float(similarity)
        })

    results = sorted(
        results,
        key=lambda x: x["similarity"],
        reverse=True
    )

    return results[:top_k]