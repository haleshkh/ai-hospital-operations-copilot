from app.rag.document_loader import load_pdf
from app.rag.chunking import create_chunks
from app.rag.vector_store import store_chunks


docs = load_pdf(
    "data/pdfs/blood_report.pdf"
)

chunks = create_chunks(docs)

vector_db = store_chunks(chunks)

print("Vector Database Created Successfully")

print("Total Chunks Stored:", len(chunks))