
import os
from pypdf import PdfReader
from langchain_core.documents import Document


def load_pdf(file_path):

    # Open the PDF
    reader = PdfReader(file_path)

    documents = []

    # Read each page
    for page_number, page in enumerate(reader.pages, start=1):

        # Extract text
        text = page.extract_text()

        # Check whether text exists
        if text and text.strip():

            document = Document(
                page_content=text,
                metadata={
                    "source": os.path.basename(file_path),
                    "page": page_number
                }
            )

            documents.append(document)

    return documents
