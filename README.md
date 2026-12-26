# natural-language-to-bash

Turns a plain-English request into a bash command, using a 7B model that runs on your own machine. If the command fails, the model sees the error and tries again.

```
"count the python files here"  ->  find . -name '*.py' | wc -l
```

It solves **63.7%** of the 300 tasks in the [NL2SH-ALFA](https://huggingface.co/datasets/westenfelder/NL2SH-ALFA) test set, with no training. The [paper behind the benchmark](https://arxiv.org/abs/2502.06858) reports 61% for the same model without self-correction.

## Results

Self-correction only helped once the sandbox matched the environment the tasks are scored in.

| Setup | Solved | Retries | Fixed | Broken |
|---|---|---|---|---|
| One try, no self-correction | 185 / 300 (61.7%) | - | - | - |
| Retry on an error code or any error text | 184 / 300 (61.3%) | 135 | 11 | 12 |
| Retry on an error code only | 183 / 300 (61.0%) | 100 | 9 | 11 |
| **Same, in a sandbox that matches the scorer** | **191 / 300 (63.7%)** | **58** | **9** | **3** |

*Fixed* and *Broken* compare each setup with the single try.

- **Why the sandbox matters:** in a fresh container, correct commands failed because files from earlier tasks were missing. The model then "fixed" commands that were already right.
- **How sure is this:** the gain is six tasks, from one run per setup, and the scorer has some noise. Treat it as a promising sign, not proof.
- **What it can't catch:** many wrong commands run without an error, so they never trigger a retry.

## How it works

1. **Translate:** the model writes one command, returned as JSON so there is nothing to clean up.
2. **Run:** the command runs in a Docker copy of the task's environment, with a 10-second limit.
3. **Fix:** if it fails, the model gets the error and tries again, at most twice. It never sees the correct answer.

Model replies are cached in SQLite, so repeated runs are fast.

Stack: Python, `qwen2.5-coder:7b` through Ollama, Docker, SQLite, MCP.

## How to run

Needs [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com). The evaluation also needs Docker.

```bash
uv sync
ollama pull qwen2.5-coder:7b
```

**As a tool for other apps**, over [MCP](https://modelcontextprotocol.io):

```bash
uv run python -m natural_language_to_bash.server
```

This serves one tool, `suggest_command`, at `http://127.0.0.1:8100/mcp`. It makes a single try and only suggests the command. It never runs it.

**The evaluation:**

```bash
uv run python eval/baseline.py
uv run python eval/selfcorrect.py
```
