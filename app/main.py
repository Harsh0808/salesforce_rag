from app.embeddings.embedder import embed_texts
from app.retrieval.retriever import Retriever
from app.llm.client import generate_answer


def ask(question: str) -> str:
    retriever = Retriever()

    q_embedding = embed_texts([question])[0]
    chunks = retriever.search(q_embedding)

    if not chunks:
        return "I don't know."

    context = "\n\n".join(c["content"] for c in chunks)

    with open("app/prompts/system.txt") as f:
        system_prompt = f.read()

    return generate_answer(system_prompt, context, question)


def main():
    print("Ask a Salesforce question (or 'exit'):")

    while True:
        question = input("> ").strip()
        if question.lower() == "exit":
            break

        answer = ask(question)
        print("\nAnswer:\n", answer)


if __name__ == "__main__":
    main()
