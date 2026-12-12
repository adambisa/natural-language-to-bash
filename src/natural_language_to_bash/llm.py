import ollama
import hashlib

from pydantic import BaseModel, ValidationError


class Command(BaseModel):
    command: str

from natural_language_to_bash.cache import fetch_cached, insert_cached

MODEL = "qwen2.5-coder:7b"


def call_llm(prompt: str, schema: dict | None = None, model: str = MODEL) -> str:
    key = hashlib.sha256(f"{model}\n{schema}\n{prompt}".encode()).hexdigest()
    cached = fetch_cached(key)
    if cached is not None:
        return cached
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        format=schema,
        options={"temperature": 0, "num_predict": 200},
    )
    text = response["message"]["content"]
    insert_cached(key, text)
    return text

PROMPT = "Translate this instruction into one bash command. Reply with only the command.\n\n"

class Command(BaseModel):
    command: str

def translate(task: str) -> str:
    reply = call_llm(PROMPT + task, Command.model_json_schema())
    try:
        return Command.model_validate_json(reply).command
    except ValidationError:
        return ""