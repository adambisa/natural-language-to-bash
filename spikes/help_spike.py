import subprocess

from natural_language_to_bash.llm import call_llm

NAME = "qospijfsaiph"


def get_help(*args):
    cmd = ["python", "spikes/vault.py", *args, "--help"]
    return subprocess.run(cmd, check=False, capture_output=True, text=True).stdout


TASKS = [
    ("store something under the label prod for 2 hours", f"{NAME} stash --lbl prod --ttl-h 2"),
    ("save an entry labelled backup that never expires", f"{NAME} stash --lbl backup"),
    ("show what's stored under prod", f"{NAME} peek --lbl prod"),
    ("delete everything older than a day", f"{NAME} purge --older-h 24"),
    ("clear out entries older than a week", f"{NAME} purge --older-h 168"),
]

if __name__ == "__main__":
    help_text = get_help() + get_help("stash") + get_help("peek") + get_help("purge")
    for task, gold in TASKS:
        base = f"Write one bash command using the {NAME} CLI: {task}. Reply only with the command, no markdown."
        plain = call_llm(base)
        docs = call_llm(base + f"\n\n{NAME} help:\n{help_text}")
        print(f"\nTASK  {task}\ngold  {gold}\nplain {plain}\ndocs  {docs}")