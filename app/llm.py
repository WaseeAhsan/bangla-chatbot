import requests

from app.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_API_URL,
    OPENROUTER_MODEL,
    NO_ANSWER_TOKEN,
)


def generate_answer(query: str, context: str) -> str:
    """Generate an answer from OpenRouter using retrieved FAQ context."""
    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY is not configured")

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "Bangla RAG Assistant",
    }

    system_prompt = (
        "You are a Bangla FAQ assistant for a closed-book dataset. "
        "Use only the given CONTEXT. Never use outside knowledge. "
        f"If the answer is not clearly supported by CONTEXT, return exactly: {NO_ANSWER_TOKEN}. "
        "Do not explain, do not add extra text when returning the token. "
        "If answerable, respond in Bangla in 1-3 concise sentences."
    )

    payload = {
        "model": OPENROUTER_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": (
                    f"Question:\n{query}\n\n"
                    f"CONTEXT:\n{context}\n\n"
                    "Task:\n"
                    "1) Check whether CONTEXT directly supports the answer.\n"
                    f"2) If not supported, output exactly {NO_ANSWER_TOKEN}.\n"
                    "3) If supported, output only the final Bangla answer."
                ),
            },
        ],
        "temperature": 0.0,
    }

    response = requests.post(
        OPENROUTER_API_URL,
        headers=headers,
        json=payload,
        timeout=25,
    )
    response.raise_for_status()

    data = response.json()
    content = data["choices"][0]["message"]["content"].strip()
    if content.strip().upper() == NO_ANSWER_TOKEN:
        return NO_ANSWER_TOKEN
    return content
