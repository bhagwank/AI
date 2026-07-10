from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 2}
)

documents = retriever.invoke(
    "Explain Docker"
)

for doc in documents:
    print(doc.page_content)
    print("=" * 60)
