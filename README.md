\# Aria Chatbot 🤖



A conversational AI chatbot built with Python, powered by Groq's free LLaMA model.



\## Features

\- 💬 CLI chatbot with streaming responses

\- 🌐 Web UI with browser-based chat interface

\- 🧠 Multi-turn conversation memory

\- 💾 Auto-saves chat history as JSON

\- 🎭 Custom AI persona (Aria)



\## Tech Stack

\- Python 3.13

\- Groq API (free tier) — LLaMA 3.3 70B model

\- Flask — web server

\- python-dotenv — environment variables



\## Setup



\### 1. Clone the repo

```bash

git clone https://github.com/jpremijeev/claude-chatbot.git

cd claude-chatbot

```



\### 2. Create virtual environment

```bash

python -m venv venv

venv\\Scripts\\Activate.ps1  # Windows

```



\### 3. Install dependencies

```bash

pip install groq flask python-dotenv

```



\### 4. Add your API key

Create a `.env` file:

