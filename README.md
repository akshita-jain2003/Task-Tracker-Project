# Daily Task Tracker

Daily Task Tracker is a Google Chat integrated application that helps individuals and teams manage, organize, and track their daily tasks using natural language commands. The system leverages AI-powered intent detection to simplify task management and improve productivity.

## 🚀 Features

* User Registration
* Add Tasks Using Natural Language
* Show Tasks
* Complete Tasks
* Delete Tasks
* Mark All Tasks as Completed
* Google Sheets Integration
* Multi-User Support
* Groq AI Intent Detection
* Automated Task Reminders

## 🛠️ Tech Stack

* Python
* Flask
* Google Chat API
* Google Sheets API
* GSpread
* Groq (Llama 3.1 8B)
* Ngrok
* Render

## 📋 Example Commands

### Add a Task

```text
Need to prepare report for 2 hours
```

### Show Tasks

```text
Show my tasks
```

### Complete a Task

```text
I completed DSA
```

### Delete a Task

```text
Delete PPT task
```

### Mark All Tasks Completed

```text
Mark everything done
```

## ⚙️ How It Works

1. Users interact with the bot through Google Chat.
2. The message is processed using Groq AI for intent detection.
3. Based on the identified intent, the bot performs the required action.
4. Task and user data are stored in Google Sheets.
5. The bot sends an appropriate response back to Google Chat.

## 📊 Project Architecture

```text
Google Chat
      │
      ▼
   Flask App
      │
      ▼
   Groq AI
      │
      ▼
 Google Sheets
```

## 🌟 Benefits

* Easy task management through chat
* No need for complex dashboards
* Real-time task tracking
* Team collaboration support
* AI-powered command understanding
* Lightweight and cost-effective solution

## 📌 Future Enhancements

* Task Priorities
* Due Date Management
* Email Notifications
* Weekly Progress Reports
* Analytics Dashboard
* Team Performance Tracking

## 👩‍💻 Author

Akshita Jain

B.Tech – Artificial Intelligence and Data Science

Jaipur Engineering College and Research Centre (JECRC)

## 📄 License

This project is developed for educational and learning purposes.
