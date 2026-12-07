# AI Chatbot Assistant

A simple AI chatbot built using Python and the Groq API.

This project allows users to chat with an AI model, maintain conversation history, and save conversations locally.

## 1. What does this project do?

You type a message, the chatbot sends it to an AI model through Groq, and the AI sends a response.

### Simple example

```text
You: Hello!

Bot: Hello! How can I help you today?

You: What is Python?

Bot: Python is a popular programming language.
```

## 2. How does it work?

The following diagram shows how a message travels through the application.

```mermaid
flowchart TD
    A["User enters a message"] --> B["main.py"]
    B --> C["chatbot.py"]
    C --> D["Groq API"]
    D --> E["AI model generates response"]
    E --> C
    C --> F["memory.py"]
    F --> G["Save conversation as JSON"]
    C --> H["Display response to user"]
```

## 3. Project Architecture

Each Python file has a separate responsibility.

```mermaid
flowchart TD
    A["main.py"] --> B["config.py"]
    A --> C["chatbot.py"]
    A --> D["memory.py"]
    C --> D
    D --> E["models.py"]
    C --> F["Groq API"]
    D --> G["data/ folder"]
```

| File | Responsibility |
|---|---|
| `main.py` | Starts the chatbot and accepts user messages |
| `config.py` | Loads API key and configuration |
| `chatbot.py` | Sends messages to Groq and receives responses |
| `memory.py` | Manages conversation history |
| `models.py` | Defines the structure of messages and conversations |

## 4. Technologies Used

| Technology | Why is it used? |
|---|---|
| Python | Main programming language |
| Groq API | Connects the chatbot to an AI model |
| Asyncio | Handles asynchronous operations |
| Pydantic | Validates data |
| Python-dotenv | Loads environment variables |
| JSON | Stores conversations |

## 5. Project Structure

```text
ai-chatbot-usingHTTP/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── chatbot.py
│   ├── memory.py
│   └── models.py
│
├── data/
│   └── Conversation JSON files
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 6. How Conversation Memory Works

The chatbot stores previous messages so that it can understand the conversation.

```mermaid
flowchart TD
    A["User sends message"] --> B["Store user message"]
    B --> C["Get previous messages"]
    C --> D["Send message history to Groq"]
    D --> E["Receive AI response"]
    E --> F["Store AI response"]
    F --> G["Save conversation to JSON"]
```

For example:

```text
User: My name is Alex.

Bot: Nice to meet you, Alex!

User: What is my name?

Bot: Your name is Alex.
```

The chatbot uses the previous messages in the current session to answer the second question.

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/tanusrialekhya/ai-chatbot-usingHTTP.git
```

### Step 2: Open the project folder

```bash
cd ai-chatbot-usingHTTP
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## 8. Configure the Groq API

Create a `.env` file in the project folder.

Add:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
DEFAULT_SESSION_NAME=chat
LOG_LEVEL=INFO
```

Get your API key here:

https://console.groq.com/keys

Never upload your `.env` file to GitHub.

## 9. Run the Chatbot

Run:

```bash
python main.py
```

The chatbot will start in your terminal.

### Available Commands

| Command | Action |
|---|---|
| `/new` | Start a new conversation |
| `/quit` | Exit the chatbot |
| `quit` | Exit the chatbot |
| `exit` | Exit the chatbot |

## 10. Future Improvements

```mermaid
flowchart TD
    A["Current Chatbot"] --> B["Streaming Responses"]
    A --> C["Reopen Previous Chats"]
    A --> D["Custom System Prompts"]
    A --> E["Better Conversation Memory"]
    A --> F["Automated Testing"]
    A --> G["Web Interface"]
```

## 11. Author

**Tanusri Alekhya**

GitHub: https://github.com/tanusrialekhya
