import gspread
from datetime import datetime
import os
import json
from google.oauth2.service_account import Credentials


# ---------------- CONNECT ----------------

creds_dict = json.loads(
    os.environ["GOOGLE_CREDENTIALS"]
)

creds = Credentials.from_service_account_info(
    creds_dict,
    scopes=[
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]
)

gc = gspread.authorize(creds)
sheet = gc.open(
    "Daily Task Tracker"
).worksheet("Tasks")

users_sheet = gc.open(
    "Daily Task Tracker"
).worksheet("Users")


# ---------------- ADD TASK ----------------

def add_task_to_sheet(
    task_id,
    user_name,
    task_name,
    estimated_time
):

    now = datetime.now()

    sheet.append_row([
        task_id,
        now.strftime("%Y-%m-%d"),
        now.strftime("%I:%M %p"),
        user_name,
        task_name,
        estimated_time,
        "Pending",
        ""
    ])


# ---------------- COMPLETE TASK ----------------

def mark_task_completed(task_id):

    records = sheet.get_all_records()

    for row_num, row in enumerate(
        records,
        start=2
    ):

        if (
            str(row["Task ID"]) == str(task_id)
            and row["Status"] == "Pending"
        ):

            now = datetime.now()

            # Status column
            sheet.update_cell(
                row_num,
                7,
                "Completed"
            )

            # Completion Time column
            sheet.update_cell(
                row_num,
                8,
                now.strftime(
                    "%Y-%m-%d %I:%M %p"
                )
            )

            return True

    return False

# ---------------- USERS ----------------

def load_users_from_sheet():


    records = users_sheet.get_all_records()

    users = []

    for row in records:

        users.append({
            "user_id": row["User ID"],
            "name": row["Name"],
            "email": row["Email"],
            "space": row["Space"]
        })

    return users


def save_user_to_sheet(
    user_id,
    name,
    email,
    space
    ):

    
    users_sheet.append_row([
        user_id,
        name,
        email,
        space
    ])






