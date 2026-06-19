# 🤖 Generative AI Project 1

## Custom AI Chatbot with Memory

A conversational AI chatbot built using Google's Gemini API that maintains conversation history and remembers previous user interactions during a live session.

---

## 🚀 Features

* Gemini API Integration
* Conversation Memory
* Context Preservation
* Terminal-Based Chat Interface
* Environment Variable Support
* Modular Code Structure

---

## 🛠️ Technologies Used

* Python
* Google Gemini API
* python-dotenv

---

## 📂 Project Structure

```text
genai-project-01-chatbot-memory/

├── app.py
├── chatbot.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore

├── screenshots/
│   ├── chatbot-running.png
│   └── memory-test.png

└── docs/
    └── Project1.pdf
```

---

## ⚙️ Installation

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Environment File

Create a `.env` file and add:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

### Run Project

```bash
python app.py
```

---

## 💬 Memory Demonstration

Example:

```text
User: My name is Shubhomoy

Bot: Nice to meet you, Shubhomoy.

User: What is my name?

Bot: Your name is Shubhomoy.
```

This demonstrates that the chatbot successfully remembers previous messages within the current session.

---

## 📸 Screenshots

Project screenshots are available in the `screenshots` folder.

---

## 🎯 Learning Outcomes

Through this project, I learned:

* API Integration
* Session State Management
* Environment Variables
* Conversation History Handling
* Context Preservation in LLM Applications

---

## 🔮 Future Improvements

* Persistent Memory using SQLite/MongoDB
* Streamlit Web Interface
* Multi-Session Chat Support
* PDF Question Answering
* Voice-Based Interaction
* Retrieval-Augmented Generation (RAG)

---

## 👨‍💻 Author

Shubhomoy Sarkar


