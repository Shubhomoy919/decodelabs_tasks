# 🤖 Intelligent Code Reviewer & Explainer

## Project Overview

An AI-powered code review application built using Google's Gemini API that analyzes source code files, identifies bugs, explains code functionality, and generates optimized code recommendations.

The project helps developers improve code quality by providing structured bug reports, code explanations, and refactored solutions.

---

## 🚀 Features

* Gemini API Integration
* Automated Bug Detection
* Code Explanation in Plain Language
* Refactored Code Generation
* Multi-Language Support
* Language Detection
* Error Handling
* Structured Review Reports

---

## 🛠️ Technologies Used

* Python
* Google Gemini API
* python-dotenv

---

## 📂 Project Structure

```text
genai-code-reviewer/

├── app.py
├── reviewer.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore

├── sample.py
├── sample.js
├── sample.java

└── screenshots/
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

## 💬 Example Usage

Input:

```text
Enter file name: sample.py
```

Output:

```text
## BUG_REPORT

- Division by zero may occur.

## CODE_EXPLANATION

The code performs a division operation and prints the result.

## REFACTORED_CODE

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

---

## 📸 Screenshots

Project screenshots demonstrating code analysis, bug detection, and code refactoring are available in the `screenshots` folder.

---

## 🎯 Learning Outcomes

Through this project, I learned:

* Large Language Model (LLM) Integration
* Prompt Engineering
* Structured Output Generation
* File Handling and Validation
* Error Handling
* AI-Powered Code Analysis
* Software Project Organization
* API Integration using Python

---

## 🔮 Future Improvements

* Streamlit-Based Web Interface
* Drag-and-Drop File Upload
* GitHub Repository Analysis
* Security Vulnerability Detection
* Code Quality Scoring
* PDF Report Generation
* Multi-File Project Analysis
* AI-Powered Repository Chat Assistant

---

## 👨‍💻 Author

Shubhomoy Sarkar

