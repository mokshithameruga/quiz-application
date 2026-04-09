# 🧠 Quiz Application (CLI) — Python

A command-line based Quiz Application built with Python that tests your knowledge
with multiple-choice questions, tracks your score, and saves results to a leaderboard.

---

## 📌 Features

- 📂 Loads questions dynamically from a JSON file
- 🔀 Randomizes question order every session
- ⏭️ Skip questions using 's' key
- ✅ Real-time correct/incorrect feedback after each answer
- ⏱️ Tracks total time taken for the quiz
- 📊 Displays final score with percentage and performance message
- 🔍 End-of-quiz review screen with correct answers and explanations
- 🏆 Leaderboard that saves and ranks all player scores

---

## 🛠️ Technologies Used

| Module | Purpose |
|--------|---------|
| `json` | Load questions and save/load scores |
| `random` | Shuffle questions each session |
| `time` | Track quiz duration and record date |
| `os` | File path handling |
| `sys` | Exit on critical errors |

---

## 📁 Project Structure

## 📁 Project Structure

```
quiz_app/
│
├── quiz.py          → Main application script
├── questions.json   → Question bank (add your own questions!)
├── scores.json      → Auto-generated leaderboard file
└── README.md        → Project documentation
```