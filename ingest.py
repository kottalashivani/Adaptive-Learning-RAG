
from document_processing.document_loader import load_pdf
from document_processing.text_splitter import split_documents
from rag.vector_store import store_documents

PDF_PATH = "data/uploads/R22 OOP UNIT 1-5.pdf"

print("Loading PDF...")

documents = load_pdf(PDF_PATH)

print("Splitting PDF into chunks...")

chunks = split_documents(documents)

print("Total chunks:", len(chunks))

print("Creating embeddings and storing in SQLite...")

store_documents(chunks)

print("PDF successfully stored in SQLite!")
