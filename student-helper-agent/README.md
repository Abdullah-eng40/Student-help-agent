# Student Helper Agent

A modular academic assistant built with LangChain, LangGraph, and Google Gemini.

## Features

- Course schedule lookup
- AI glossary definitions
- Study-hour calculations
- Sample quiz questions
- Thread-scoped conversation memory (in-memory, development only)
- Pydantic structured study plans

## Requirements

- Python 3.10+
- A Google AI Studio API key
- Internet access for Gemini API calls

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and set `GOOGLE_API_KEY` to your key from
https://aistudio.google.com/apikey.

The default model is `google_genai:gemini-2.5-flash`. Change `MODEL_NAME`
in `.env` if that model is unavailable to your account.

## Run

```powershell
python app.py
```

Try asking:
- `Hi, my name is Ali.`
- `When is my LangChain class?`
- `What is an agent?`
- `I have 5 topics, 1.5 hours each. How much time do I need?`
- `Give me a Python quiz question.`
- `What's my name?`

Generate a structured study plan with the command:

```text
/plan LangChain basics 1.5
```

## Tests

```powershell
pytest -v
```

The unit tests exercise the local tools and do not require a Gemini API call.

## Important notes

- Schedule and quiz content is sample data. Replace it with real institutional data.
- `InMemorySaver` stores conversation state only while the process is running.
  Use a persistent LangGraph checkpointer/database for production.
- Never commit `.env` or expose your API key.
- The agent's memory is scoped by `thread_id`; use a different ID for each student
  or conversation as appropriate.
