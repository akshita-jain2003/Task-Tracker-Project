from flask import Flask, request, jsonify
import uuid

from ai_processor import process_message
from ai_actions import execute_ai_action

from task_manager import (
    
    load_tasks,
    save_tasks
)
from sheet_manager import (
load_users_from_sheet,
save_user_to_sheet
)

app = Flask(__name__)


@app.route("/", methods=["POST"])
def google_chat():

    data = request.get_json()

    print(data)

    # Ignore non-message events
    if data.get("type") != "MESSAGE":
        return jsonify({
            "text": "Event received"
        })

    msg = data["message"]["text"].strip()

    users = load_users_from_sheet()

    tasks = load_tasks()

    email = data["user"]["email"]

    registered_user = None

    for user in users:

        if user["email"] == email:
            registered_user = user
            break

    # ---------------- REGISTER ----------------

    if msg.lower().startswith("register "):

        custom_name = msg[9:].strip()

        user_id = data["user"]["name"]
        space = data["space"]["name"]

        already_registered = False

        for user in users:

            if user["email"] == email:
                already_registered = True
                break

        if already_registered:

            reply = (
                "✅ You are already registered.\n\n"
                f"Email: {email}"
            )

        else:

            save_user_to_sheet(
                user_id,
                custom_name,
                email,
                space
                )


            reply = (
                f"✅ Welcome {custom_name}! 🎉\n\n"
                "You can now start using Daily Task Tracker."
            )

        return jsonify({"text": reply})

    # ---------------- CHECK REGISTRATION ----------------

    if not registered_user:

        return jsonify({
            "text":
            "Hi 👋\n\n"
            "Please register first.\n\n"
            "Use:\n"
            "register <name>"
        })

    # ---------------- GREETINGS ----------------

    message = msg.lower().strip()

    if (
        message.startswith("hi")
        or message.startswith("hey")
        or message.startswith("hello")
    ):
        return jsonify({
            "text":
            f"Hi {registered_user['name']} 👋\n\n"
            "How can I help you today?"
        })
    
       
    # ---------------- AI PROCESSING ----------------

    result = process_message(
        msg,
        tasks.get(email, [])
    )

    print("AI Result:", result)

    reply = execute_ai_action(
        result,
        email,
        tasks,
        save_tasks,
        registered_user["name"]
    )

    return jsonify({
        "text": reply
    })


if __name__ == "__main__":

    print("🚀 Daily Task Tracker Started")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )