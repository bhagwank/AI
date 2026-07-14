Folder	Responsibility
api/	FastAPI route definitions (/upload, /ask, etc.)
services/	Business logic called by the API
rag/	LangChain, Ollama, retrieval, prompt logic
db/	ChromaDB initialization and access
models/	Pydantic request/response models
core/	Configuration and logging
utils/	Helper functions
tests/	Unit and integration tests
documents/	Original PDFs
uploads/	Uploaded files
chroma_db/	Persistent vector database
logs/	Application logs