
from pathlib import Path
from pypdf import PdfReader


def extract_text_from_pdf(file_path: str) -> list[dict]:

    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            document = {
                "page_content": text,
                "metadata": {
                    "source": Path(file_path).name,
                    "page": page_number
                }
            }

            documents.append(document)

    return documents
