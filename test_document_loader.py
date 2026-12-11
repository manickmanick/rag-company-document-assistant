from pathlib import Path

from app.services.document_loader import extract_text_from_pdf

# Project root directory
BASE_DIR = Path(__file__).resolve().parent


# PDF file path
pdf_path = BASE_DIR / "documents" / "company-leave-policy.pdf"


result = extract_text_from_pdf(pdf_path)


print("Extracted PDF")
print("=======================")

print(result)