
from pathlib import Path

from app.services.document_loader import extract_text_from_pdf
from app.services.text_splitter import split_documents

BASE_DIR = Path(__file__).resolve().parent

pdf_path = BASE_DIR / "documents" / "company-leave-policy.pdf"

documents = extract_text_from_pdf(str(pdf_path))


chunks = split_documents(
    documents,
    chunk_size=100,
    chunk_overlap=20
)

print("\nGenerated Chunks:")

for chunk in chunks:
    print("\nChunk:")
    print(chunk["page_content"])

    print("Metadata:")
    print(chunk["metadata"])

    print("-----------------------")
