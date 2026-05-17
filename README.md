# 💻 DevAssist AI — AI Coding Workspace

## 🚀 Live Demo
**[Try DevAssist AI →](https://devassist-ai-production.up.railway.app)**

> Your AI-powered coding workspace — completely free. No signup required.

---

## 🎯 The Problem It Solves

Developers constantly need help with:
- Understanding someone else's code
- Debugging errors at 2am with no one to ask
- Generating boilerplate code quickly
- Learning what a function or file actually does

Stack Overflow takes time. ChatGPT is generic.
DevAssist AI is built specifically for coding — 
with tools designed for each task.

---

## ✨ Features

| Tool | What it does |
|------|-------------|
| 💬 AI Chat | ChatGPT-like coding assistant with memory — ask any programming question |
| 🔍 Code Explainer | Paste any code and get a clear plain English explanation line by line |
| 🐛 Code Debugger | Paste broken code + error message → get the bug identified and fixed |
| ⚡ Code Generator | Describe what you want → get clean, commented, working code |
| 📁 File Analyzer | Upload any .py file and ask questions about it |

---

## 🛠️ Tech Stack
Frontend:     Streamlit
AI Model:     Claude API (Anthropic) — claude-haiku
Deployment:   Docker + Railway
Language:     Python 3.11

---

## 🏗️ Architecture
devassist-ai/
app.py                  ← Main entry point + navigation
pages/
chat.py             ← AI Chat with conversation history
explainer.py        ← Code explanation feature
debugger.py         ← Bug detection and fixing
generator.py        ← Code generation from description
file_analyzer.py    ← Python file upload and analysis
core/
llm.py              ← Central Claude API module
Dockerfile              ← Container configuration
requirements.txt        ← Dependencies

---

## 💡 How Each Feature Works

**💬 AI Chat**
Maintains full conversation history in session state.
Sends complete history with every API call so the
model remembers context across multiple messages.
Uses streaming so responses appear token by token.

**🔍 Code Explainer**
Sends code with a carefully engineered system prompt
that structures the explanation — overview first,
then line by line breakdown, then key concepts.

**🐛 Code Debugger**
Accepts both the broken code and the error message.
System prompt instructs Claude to identify the bug,
explain why it occurs, provide fixed code, explain
what changed, and give a prevention tip.

**⚡ Code Generator**
Takes a natural language description and generates
clean, commented, production-quality code with a
usage example. Supports complexity and style options.

**📁 File Analyzer**
Reads uploaded .py files, shows file statistics,
and answers any question about the codebase —
from explaining functions to finding bugs to
code quality reviews.

---

## 🎯 Example Use Cases
"Explain what this recursive function does"
"My code throws KeyError: 'name' — fix it"
"Generate a Python class for a bank account"
"What does this entire file do?"
"Find potential bugs in my uploaded code"

---

## 📊 What I Learned Building This

- How to build multi-feature Streamlit applications
- Streaming LLM responses for real-time user experience
- Prompt engineering for consistent structured outputs
- Managing conversation history for multi-turn chat
- Dockerizing and deploying Python applications
- Cost-efficient model selection (Haiku vs Sonnet)

---

## 🔮 Future Improvements

- [ ] Add support for more programming languages
- [ ] Save chat history across sessions (database)
- [ ] Add code execution sandbox (run generated code)
- [ ] Support JavaScript and TypeScript file analysis

---

## 👩‍💻 Built By

**Reena Patel** — AI Engineer

- 🔗 [LinkedIn](https://linkedin.com/in/yourprofile)
- 💻 [GitHub](https://github.com/patelreena2904)
- 🧭 [CareerCompass AI](https://careercompassai-production.up.railway.app)

---
*Built with Claude AI · Streamlit · Docker · Railway*
