from fastapi import FastAPI
from pydantic import BaseModel
from app.main import ask

app = FastAPI(title="Salesforce RAG API")


class QueryRequest(BaseModel):
    question: str


@app.post("/query")
def query(request: QueryRequest):
    return {"answer": ask(request.question)}


@app.get("/health")
def health():
    return {"status": "ok"}
