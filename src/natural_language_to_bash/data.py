from datasets import load_dataset

DATASET = "westenfelder/NL2SH-ALFA"


def fetch_tasks(split: str) -> list[dict]:
    ds = load_dataset(DATASET, split, split="train")
    return [
        {
            "nl": row["nl"],
            "bash": row["bash"],
            "bash2": row.get("bash2"),
            "difficulty": row.get("difficulty"),
        }
        for row in ds
    ]


if __name__ == "__main__":
    test = fetch_tasks("test")
    train = fetch_tasks("train")
    print(len(test), len(train))
    for task in test[:5]:
        print(task)