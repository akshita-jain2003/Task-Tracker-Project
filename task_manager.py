import json
import os
from datetime import datetime, timedelta


TASKS_FILE = "tasks.json"
USERS_FILE = "users.json"


# ---------------- USERS ----------------



# ---------------- TASKS ----------------

def load_tasks():

    if not os.path.exists(TASKS_FILE):
        return {}

    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except:
        return {}


def save_tasks(tasks):

    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


# ---------------- CLEANUP ----------------

def cleanup_completed_tasks():

    tasks = load_tasks()

    now = datetime.now()

    changed = False

    for email in list(tasks.keys()):

        filtered_tasks = []

        for task in tasks[email]:

            if task["status"] != "completed":
                filtered_tasks.append(task)
                continue

            completed_at = task.get("completed_at")

            if not completed_at:
                continue

            try:

                completed_time = datetime.fromisoformat(
                    completed_at
                )

                age = now - completed_time

                if age < timedelta(hours=24):
                    filtered_tasks.append(task)

                else:
                    changed = True

            except:
                filtered_tasks.append(task)

        tasks[email] = filtered_tasks

    if changed:
        save_tasks(tasks)

    return tasks