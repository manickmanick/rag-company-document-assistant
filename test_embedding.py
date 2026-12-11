
from app.services.embedding_service import generate_embeddings

texts = [
    "I want to learn Java programming.",
    "I want to become a Java developer.",
    "The weather is very hot today."
]

embeddings = generate_embeddings(texts)

for index, embedding in enumerate(embeddings):

    print(f"\nText {index + 1}")
    print(f"Embedding dimensions: {len(embedding)}")
    print(f"First 5 values: {embedding[:5]}")
