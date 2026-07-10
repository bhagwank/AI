from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

loader = PyPDFLoader("sample.pdf")

documents = loader.load()

#print(documents)

# print(documents[0].page_content)

# print(documents[0].metadata)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)
print(len(chunks))

# print(chunks[0].page_content)
# print("=" * 60)


embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)


results = vector_store.similarity_search(
    "Kubernetes",
    k=2
)

for doc in results:
    print(doc.page_content)
    print("=" * 60)