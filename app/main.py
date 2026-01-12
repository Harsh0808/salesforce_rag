from app.embeddings.embedder import embed_texts
from app.retrieval.retriever import Retriever
from app.llm.client import generate_answer

# Load once at startup
retriever = Retriever()

with open("app/prompts/system.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


def ask(question: str) -> str:
    q_embedding = embed_texts([question])[0]
    chunks = retriever.search(q_embedding)

    if not chunks:
        return "I don't know."

    context = "\n\n".join(c["content"] for c in chunks)
    return generate_answer(SYSTEM_PROMPT, context, question)