import json

from src.embeddings.embedding_model import load_embedding_model


def generate_embeddings():

    model = load_embedding_model()

    with open(
        "data/processed/water_cycle_chunks.json",
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    texts = [
        "passage: " + chunk["text"]
        for chunk in chunks
    ]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    for index, chunk in enumerate(chunks):

        chunk["embedding"] = embeddings[index].tolist()

    return chunks

if __name__ == "__main__":

    chunks = generate_embeddings()

    output_path = "data/processed/embedded_chunks.json"

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            chunks,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("Embeddings saved successfully!")
    print("Total embedded chunks:", len(chunks))
    print("Embedding dimensions:", len(chunks[0]["embedding"]))