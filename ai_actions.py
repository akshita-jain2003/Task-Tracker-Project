from datetime import datetime
import uuid

from sheet_manager import (
    add_task_to_sheet,
    mark_task_completed
)


def execute_ai_action(
    result,
    email,
    tasks,
    save_tasks,
    user_name
):

    intent = result.get("intent")

    if email not in tasks:
        tasks[email] = []

    user_tasks = tasks[email]

    # ---------------- SHOW TASKS ----------------

    if intent == "show_tasks":

        pending_tasks = [
            task
            for task in user_tasks
            if task["status"] == "pending"
        ]

        if not pending_tasks:
            return "📋 No pending tasks."

        reply = "📋 Your Pending Tasks:\n\n"

        for i, task in enumerate(
            pending_tasks,
            start=1
        ):

            time_text = task.get(
                "time",
                "No time"
            )

            reply += (
                f"{i}. {task['task']} "
                f"({time_text})\n"
            )

        return reply

    # ---------------- ADD TASK ----------------

    elif intent == "add_task":

        task_name = result.get("task")
        time_required = result.get("time")

        if not task_name:
            return "❌ Task name missing."

        task_id = str(uuid.uuid4())[:8]

        task_data = {
            "id": task_id,
            "task": task_name,
            "time": time_required,
            "status": "pending",
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }

        user_tasks.append(task_data)

        save_tasks(tasks)

        add_task_to_sheet(
            task_id,
            user_name,
            task_name,
            time_required or ""
        )

        return (
            f"✅ Task Added\n\n"
            f"Task: {task_name}\n"
            f"Time: {time_required or 'Not specified'}"
        )

    # ---------------- COMPLETE TASK ----------------

    elif intent == "complete_task":

        task_name = result.get(
            "task",
            ""
        ).lower()

        matches = []

        for task in user_tasks:

            if (
                task["status"] == "pending"
                and task_name in task["task"].lower()
            ):
                matches.append(task)

        if len(matches) == 0:
            return "❌ Task not found."

        if len(matches) > 1:

            reply = (
                "I found multiple matching tasks:\n\n"
            )

            for task in matches:

                reply += (
                    f"• {task['task']}\n"
                )

            reply += (
                "\nPlease be more specific."
            )

            return reply

        task = matches[0]

        task["status"] = "completed"
        task["completed_at"] = (
            datetime.now().isoformat()
        )

        save_tasks(tasks)

        mark_task_completed(
            task["id"]
        )

        return (
            f"✅ Completed:\n"
            f"{task['task']}"
        )

    # ---------------- DELETE TASK ----------------

    elif intent == "delete_task":

        task_name = result.get(
            "task",
            ""
        ).lower()

        for i, task in enumerate(user_tasks):

            if (
                task_name
                in task["task"].lower()
            ):

                removed_task = (
                    user_tasks.pop(i)
                )

                save_tasks(tasks)

                return (
                    f"🗑️ Deleted:\n"
                    f"{removed_task['task']}"
                )

        return "❌ Task not found."

    # ---------------- ALL DONE ----------------

    elif intent == "all_done":

        pending_tasks = [
            task
            for task in user_tasks
            if task["status"] == "pending"
        ]

        if not pending_tasks:
            return "📋 No pending tasks."

        for task in pending_tasks:

            task["status"] = "completed"

            task["completed_at"] = (
                datetime.now().isoformat()
            )

            mark_task_completed(
                task["id"]
            )

        save_tasks(tasks)

        return (
            "✅ All pending tasks "
            "marked as completed."
        )

    return (
        "Sorry, I couldn't "
        "understand that."
    )