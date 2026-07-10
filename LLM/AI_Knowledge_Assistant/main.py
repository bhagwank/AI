from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:3b"
)

response = llm.invoke("Explain Docker in simple words.")

print(response.content)