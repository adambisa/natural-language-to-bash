import ollama
import hashlib

from pydantic import BaseModel, ValidationError

from natural_language_to_bash.sandbox import run_command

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

FIX_PROMPT = "Instruction: {task}\nYour command: {command}\nIt failed with :\n{feedback}\n Reply with a corrected bash command.\n"

def fix_command(task: str, command: str, feedback: str) -> str:
    filled = FIX_PROMPT.format(task=task, command=command, feedback=feedback)
    reply = call_llm(filled, Command.model_json_schema(), MODEL)
    return Command.model_validate_json(reply).command

def solve(task: str, index : int, max_retries: int = 2) -> tuple[str, int]:
    command = translate(task)
    fixes = 0
    for attempt in range(max_retries):
        rc, stdout, stderr = run_command(command, index)

        if rc == 0:
            break
        feedback = f"exit code: {rc}\n stdout: {stdout}\n stderr: {stderr}\n"
        command = fix_command(task, command, feedback)

        fixes += 1
    return command, fixes