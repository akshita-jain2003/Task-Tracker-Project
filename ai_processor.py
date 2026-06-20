from groq import Groq
import json
import os

client = Groq(
    api_key= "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"
)


def process_message(message, user_tasks):

    pending_tasks = [
        task["task"]
        for task in user_tasks
        if task["status"] == "pending"
    ]

    prompt = f"""
You are an AI assistant for a Daily Task Tracker.

Current pending tasks:
{pending_tasks}

User message:
"{message}"

Return ONLY valid JSON.

Valid intents:

1. add_task
2. complete_task
3. delete_task
4. show_tasks
5. all_done
6. unknown

Rules:

- Return ONLY JSON.
- Do not explain anything.
- Do not use markdown.
- Never return task lists.
- Never return text outside JSON.

Examples:

User:
Show my tasks

Output:
{{
    "intent": "show_tasks"
}}

User:
What tasks do I have?

Output:
{{
    "intent": "show_tasks"
}}

User:
List my tasks

Output:
{{
    "intent": "show_tasks"
}}

User:
Need to prepare report for 3 hours

Output:
{{
    "intent": "add_task",
    "task": "Report",
    "time": "3 hours"
}}

User:
Prepare PPT

Output:
{{
    "intent": "add_task",
    "task": "PPT",
    "time": null
}}

User:
Work on DSA for 2 hours

Output:
{{
    "intent": "add_task",
    "task": "DSA",
    "time": "2 hours"
}}

User:
I completed DSA

Output:
{{
    "intent": "complete_task",
    "task": "DSA"
}}

User:
Finished DSA

Output:
{{
    "intent": "complete_task",
    "task": "DSA"
}}

User:
Done with report

Output:
{{
    "intent": "complete_task",
    "task": "Report"
}}

User:
Delete PPT task

Output:
{{
    "intent": "delete_task",
    "task": "PPT"
}}

User:
Remove report

Output:
{{
    "intent": "delete_task",
    "task": "Report"
}}

User:
Mark everything done

Output:
{{
    "intent": "all_done"
}}

User:
Complete all tasks

Output:
{{
    "intent": "all_done"
}}

If intent cannot be determined:

{{
    "intent": "unknown"
}}
"""

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            temperature=0,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )

        return json.loads(content)

    except Exception as e:

        print("AI Error:", e)

        return {
            "intent": "unknown"
        }
