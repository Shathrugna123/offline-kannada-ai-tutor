from src.embeddings.embedding_model import load_embedding_model


model = load_embedding_model()

print("Embedding model loaded successfully")

print("Embedding dimensions:", model.get_embedding_dimension())