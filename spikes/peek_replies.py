from natural_language_to_bash.data import fetch_tasks
from natural_language_to_bash.llm import translate

for task in fetch_tasks("test")[:10]:
    print(repr(translate(task["nl"])))