from google.oauth2 import service_account
from googleapiclient.discovery import build

from task_manager import (
    load_users,
    cleanup_completed_tasks
)

# ---------------- CLEANUP ----------------

cleanup_completed_tasks()

# ---------------- GOOGLE CHAT ----------------

SCOPES = [
    "https://www.googleapis.com/auth/chat.messages"
]

creds = service_account.Credentials.from_service_account_file(
    "service_account.json",
    scopes=SCOPES
)

chat = build(
    "chat",
    "v1",
    credentials=creds
)

# ---------------- USERS ----------------

users = load_users()

# ---------------- SEND REMINDERS ----------------

for user in users:

    try:

        chat.spaces().messages().create(
            parent=user["space"],
            body={
                "text": (
                    f"Good Morning {user['name']} ☀️\n\n"
                    "What are your tasks for today?\n\n"
                    "Examples:\n"
                    "• Need to prepare report for 2 hours\n"
                    "• Work on DSA for 1 hour\n"
                    "• Create PPT presentation\n"
                )
            }
        ).execute()

        print(
            f"Reminder sent to {user['name']}"
        )

    except Exception as e:

        print(
            f"Failed for {user['name']}: {e}"
        )