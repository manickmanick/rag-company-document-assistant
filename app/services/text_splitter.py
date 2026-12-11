
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(
    documents: list[dict],
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> list[dict]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    chunks = []

    for document in documents:

        text_chunks = splitter.split_text(
            document["page_content"]
        )

        for chunk_text in text_chunks:

            chunk = {
                "page_content": chunk_text,
                "metadata": {
                    **document["metadata"],
                    "chunk_index": len(chunks)
                }
            }

            chunks.append(chunk)

    return chunks
