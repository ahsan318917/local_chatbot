# 🤖 Local AI Chatbot with Ollama

A simple command-line chatbot that runs completely offline using **Ollama** and the **Qwen 2.5** language model.

The chatbot supports:

- Conversation memory
- Streaming responses
- System prompts
- Local inference (no cloud APIs)

This project was built to understand how local Large Language Models (LLMs) work before implementing Retrieval-Augmented Generation (RAG).

---

# Features

- Local LLM using Ollama
- Streaming token-by-token responses
- Conversation history (memory)
- Custom system prompts
- Runs completely offline

---

# Project Structure

```
01-local-chatbot/
│
├── chatbot.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# How It Works

```
User Question
      │
      ▼
Conversation History
      │
      ▼
Qwen 2.5 (Ollama)
      │
      ▼
Streaming Response
```

Every user message is stored in the conversation history, allowing the model to remember previous interactions during the session.

---

# Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/01-local-chatbot.git
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run

```bash
python chatbot.py
```

Example

```
You:
What is calculus?

AI:
Calculus is the branch of mathematics that studies change...
```

Exit

```
exit
```

---

# Technologies Used

- Python
- Ollama
- Qwen 2.5
- Local LLM

---

# What I Learned

This project helped me understand:

- Running local LLMs
- Chat completion APIs
- Conversation history
- System prompts
- Streaming responses
- Building an interactive chatbot

These concepts became the foundation for later projects involving Retrieval-Augmented Generation (RAG), vector databases, and AI agents.

---

# Future Improvements

- GUI using Streamlit
- Web interface
- Voice input/output
- Multiple model selection
- Chat history persistence
- FastAPI backend