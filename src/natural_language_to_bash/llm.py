import ollama

MODEL = "qwen2.5-coder:7b"


def call_llm(prompt: str, model=MODEL) -> str:
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "num_predict": 200},
    )

    text = response["message"]["content"]

    return text
