from app.rag.retriever import get_retriever

retriever = get_retriever()

results = retriever.invoke(
    "What medicine was prescribed?"
)

for doc in results:
    print(doc.page_content)