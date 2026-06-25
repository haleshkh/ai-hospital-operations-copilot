from app.rag.retriever import get_retriever


def ask_question(question):

    retriever = get_retriever()

    results = retriever.invoke(question)

    answer = ""

    for doc in results:
        answer += doc.page_content + "\n"

    return answer