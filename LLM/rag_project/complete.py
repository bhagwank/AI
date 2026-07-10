from langchain_chroma import Chroma
from langchain_ollama import (
    ChatOllama,
    OllamaEmbeddings
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)
"""
You are a helpful AI assistant.

Use the following context to answer the user's question.

If the context contains the answer, explain it clearly.
########################################################
You are a document question answering assistant.

Rules:
1. Answer ONLY using the provided context.
2. Do NOT use your own knowledge.
3. Do NOT add extra information.
4. If the answer is not fully available in the context, say:
   "The document does not contain enough information."
"""
prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Use the following context to answer the user's question.

If the context contains the answer, explain it clearly.
                                          
Context:
{context}

Question:
{question}

If the answer is unavailable,
say you don't know.
""")

llm = ChatOllama(
    model="llama3.2:3b"
)

parser = StrOutputParser()

chain = prompt | llm | parser


def ask(question):

    docs = retriever.invoke(question)

    print("\n===== Retrieved Documents =====")

    for i, doc in enumerate(docs, start=1):
        print(f"\nChunk {i}")
        print(doc.page_content)
        print("-" * 50)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    return chain.invoke(
        {
            "context": context,
            "question": question
        }
    )


while True:

    question = input("\nQuestion : ")

    if question == "exit":
        break

    print()
    print(ask(question))