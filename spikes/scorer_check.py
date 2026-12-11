from icalfa import submit_command

from natural_language_to_bash.data import fetch_tasks

tasks = fetch_tasks("test")
for i, task in enumerate(tasks[:5]):
    score = submit_command(i, task["bash"], eval_mode="embed", eval_param=0.75)
    print(i, score, task["bash"])