from fastapi import FastAPI

from app.models import QuestionRequest
from app.rag import ask_question



app = FastAPI(
    title="RAG AI Assistant"
)



@app.get("/")
def home():

    return {
        "message":"RAG API Running"
    }



@app.post("/ask")
def ask(
    request: QuestionRequest
):

    answer = ask_question(
        request.question
    )


    return {

        "question":request.question,

        "answer":answer
    }