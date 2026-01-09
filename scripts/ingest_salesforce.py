from app.salesforce.knowledge_api import KnowledgeAPI
from app.embeddings.embedder import embed_texts
from app.embeddings.vector_store import VectorStore


def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start = end - overlap

    return chunks


def run():
    api = KnowledgeAPI()
    articles = api.fetch_articles()

    all_chunks = []
    metadatas = []

    for article in articles:
        body = " ".join(filter(None, [
            article.get("Title"),
            article.get("FAQ_Question__c"),
            article.get("FAQ_Answer__c"),
        ]))

        if not body.strip():
            continue

        chunks = chunk_text(body)

        for chunk in chunks:
            all_chunks.append(chunk)
            metadatas.append({
                "article_id": article.get("Id"),
                "title": article.get("Title"),
                "question": article.get("FAQ_Question__c"),
                "answer": article.get("FAQ_Answer__c"),
                "content": chunk,
            })

    print(f"Chunks created: {len(all_chunks)}")

    if not all_chunks:
        print("No chunks created. Exiting.")
        return

    embeddings = embed_texts(all_chunks)

    store = VectorStore(dim=len(embeddings[0]))
    store.add(embeddings, metadatas)
    store.save()

    print("INGESTION COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    run()