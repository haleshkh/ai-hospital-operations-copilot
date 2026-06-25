from langchain_chroma import Chroma

from app.rag.embeddings import get_embedding_model


def store_chunks(chunks):

    embeddings = get_embedding_model()

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    return vector_db