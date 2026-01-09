from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)
EMBED_MODEL = "text-embedding-004"


def embed_texts(texts):
    embeddings = []

    for text in texts:
        resp = client.models.embed_content(
            model=EMBED_MODEL,
            contents=text
        )
        embeddings.append(resp.embeddings[0].values)

    return embeddings
