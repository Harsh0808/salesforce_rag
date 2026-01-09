import httpx
from openai import OpenAI
from app.config import GROQ_API_KEY

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
    http_client=httpx.Client(verify=False)
)

MODEL_NAME = "llama-3.3-70b-versatile"


def generate_answer(system_prompt, context, question):
    messages = [
        {"role": "system", "content": system_prompt},
        {
            "role": "user",
            "content": (
                f"Context:\n{context}\n\n"
                f"Question:\n{question}\n\n"
                "Answer ONLY from the context above. "
                "If the answer is not present, say 'I don't know'."
            )
        }
    ]

    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.2
    )

    return resp.choices[0].message.content.strip()
