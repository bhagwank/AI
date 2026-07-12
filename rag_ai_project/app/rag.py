from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from app.vector_db import get_vector_store
from app.config import (
    LLM_MODEL,
    OLLAMA_BASE_URL
)

from dotenv import load_dotenv
load_dotenv()
vector_store = get_vector_store()

def debug_rag(question: str):

    print("=" * 60)
    print(f"Question: {question}")
    print("=" * 60)

    # Step 1: Check total documents
    collection = vector_store._collection

    total_docs = collection.count()

    print(f"\nTotal Chunks in ChromaDB: {total_docs}")

    # Step 2: Similarity Search
    docs = vector_store.similarity_search(
        question,
        k=3
    )

    print(f"\nRetrieved Chunks: {len(docs)}")

    if not docs:
        print("\n❌ No chunks were retrieved!")
        return

    for index, doc in enumerate(docs, start=1):

        print("\n" + "-" * 60)
        print(f"Chunk {index}")

        print("\nMetadata:")
        print(doc.metadata)

        print("\nContent:")
        print(doc.page_content)

    print("\n" + "=" * 60)


retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k":10,
        "fetch_k":15
    }
)

"""
You are an AI assistant that answers questions ONLY using the provided document context.

Rules:
1. Read the context carefully.
2. Answer only from the context.
3. Do not use outside knowledge.
4. Do not invent information.
5. If the answer is not available in the context, reply:
   "The document does not contain this information."

   You are a document assistant.

Answer using the context.

=====
You are an AI assistant.

Answer ONLY using the provided document.

Rules:
- Never make up information.
- Never use your own knowledge.
- If the answer is partially available, answer only with what is present.
- If the answer is missing, say:
  "The document does not contain enough information."
- Keep answers concise and accurate.

"""

prompt = ChatPromptTemplate.from_template(
"""
You are a document question answering assistant.

You MUST answer ONLY from the provided context.

Rules:

- Do not use outside knowledge.
- Do not guess.
- If the answer is not present in the context, say:
  "The provided context does not contain enough information."

Context:
{context}


Question:
{question}

Answer:
"""
)


llm = ChatOllama(
    model=os.getenv("LLM_MODEL", "llama3.2:3b"),
    base_url=os.getenv(
        "OLLAMA_BASE_URL",
        "http://host.docker.internal:11434"
    )
)

parser = StrOutputParser()


chain = (
    prompt
    | llm
    | parser
)



def ask_question(question):

   # debug_rag(question)  
    documents = retriever.invoke(question)
    print("\n===== Retrieved Documents =====")

    for i, doc in enumerate(documents, start=1):
        print(f"\nChunk {i}")
        print(doc.page_content)
        print("-" * 50)
    print("\n===== Retrieved Documents =====")

    context = "\n\n".join(
        doc.page_content
        for doc in documents
    )

    answer = chain.invoke(
        {
            "context":context,
            "question":question
        }
    )


    return answer