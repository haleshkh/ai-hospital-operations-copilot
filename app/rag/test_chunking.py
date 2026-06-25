from app.rag.document_loader import (
    load_pdf
)

from app.rag.chunking import (
    create_chunks
)

docs = load_pdf(
    "data/pdfs/blood_report.pdf"
)

chunks = create_chunks(docs)

print(
    "Total Chunks:",
    len(chunks)
)

print(
    "\nFirst Chunk:\n"
)

print(
    chunks[0].page_content
)