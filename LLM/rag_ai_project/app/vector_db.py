from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from app.config import (
    CHROMA_DB_PATH,
    EMBEDDING_MODEL
)

def get_embedding_model():

    return OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

def get_vector_store():

    embeddings = get_embedding_model()


    vector_store = Chroma(
        persist_directory=CHROMA_DB_PATH,
        embedding_function=embeddings
    )

    return vector_store