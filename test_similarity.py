
from app.services.embedding_service import generate_embeddings
from app.services.similarity_service import cosine_similarity


texts = [
    "I want to learn Java programming.",
    "I want to become a Java developer.",
    "The weather is very hot today."
]

embeddings = generate_embeddings(texts)

similarity_ab = cosine_similarity(
    embeddings[0],
    embeddings[1]
)

similarity_ac = cosine_similarity(
    embeddings[0],
    embeddings[2]
)

print("Similarity between A and B:", similarity_ab)
print("Similarity between A and C:", similarity_ac)
