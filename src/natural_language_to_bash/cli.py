import argparse

from natural_language_to_bash.llm import call_llm


def main():
    parser = argparse.ArgumentParser(
        description="parse incoming natural language commands to turn them into bash"
    )
    parser.add_argument("task")

    args = parser.parse_args()

    print(call_llm(args.task))
