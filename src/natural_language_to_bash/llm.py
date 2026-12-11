import ollama
import hashlib

from natural_language_to_bash.cache import fetch_cached, insert_cached

MODEL = "qwen2.5-coder:7b"


def call_llm(prompt: str, model=MODEL) -> str:
    key = hashlib.sha256(f"{model}\n{prompt}".encode()).hexdigest()
    cached = fetch_cached(key)
    if cached is not None:
        return cached
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "num_predict": 200},
    )

    text = response["message"]["content"]
    insert_cached(key, text)
    return text

