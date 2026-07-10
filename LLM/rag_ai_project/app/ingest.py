from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_chroma import Chroma

from app.vector_db import (
    get_embedding_model
)

from app.config import (
    CHROMA_DB_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


def ingest_pdf(pdf_path):

    print("Loading PDF...")

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    print(f"Pages Loaded : {len(documents)}")

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=CHUNK_SIZE,

        chunk_overlap=CHUNK_OVERLAP
    )
    #chunks = documents
    chunks = splitter.split_documents(
        documents
    )

    print(f"Chunks Created : {len(chunks)}")
    for i, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {i}")
        print(chunk.page_content)

    embeddings = get_embedding_model()

    Chroma.from_documents(

        documents=chunks,

        embedding=embeddings,

        persist_directory=CHROMA_DB_PATH
    )

    print("Indexing Completed!")