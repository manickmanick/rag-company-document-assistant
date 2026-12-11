from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

client = OpenAI()

MODEL_NAME = "text-embedding-3-small"


def generate_embeddings(texts:list[str]) -> list[list[float]]:

    if not texts:
        return []

    response = client.embeddings.create(
        model=MODEL_NAME,
        input=texts
    )

    embeddings = [
        item.embedding
        for item in response.data
    ]

    return embeddings