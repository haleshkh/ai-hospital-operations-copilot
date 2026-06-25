from app.rag.document_loader import load_pdf

docs = load_pdf(
    "data/pdfs/blood_report.pdf"
)

print("Total Pages:", len(docs))

print("\nPDF Content:\n")

print(docs[0].page_content)