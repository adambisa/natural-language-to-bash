import argparse
import json
from pathlib import Path

from icalfa import submit_command

from natural_language_to_bash.data import fetch_tasks
from natural_language_to_bash.llm import solve

OUT = Path("results/selfcorrect_fidelity.jsonl")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=300)
    args = parser.parse_args()

    tasks = fetch_tasks("test")[: args.limit]
    OUT.parent.mkdir(exist_ok=True)
    total = 0

    with OUT.open("w") as f:
        for i, task in enumerate(tasks):
            cmd, fixes = solve(task["nl"], i)
            score = submit_command(i, cmd, eval_mode="embed", eval_param=0.75)
            total += score
            f.write(json.dumps({"i": i, "nl": task["nl"], "gold": task["bash"], "cmd": cmd, "fixes": fixes, "score": score}) + "\n")
            print(i, score, fixes, cmd)
    print(f"accuracy: {total}/{len(tasks)} = {total / len(tasks):.1%}")


if __name__ == "__main__":
    main()