from langchain_chroma import Chroma

from app.rag.embeddings import get_embedding_model


def get_retriever():

    embeddings = get_embedding_model()

    vector_db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 2}
    )

    return retriever