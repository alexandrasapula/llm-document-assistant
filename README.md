A Django-based web application with REST API and LLM integration for working with devices and documents.

Features:
User registration and authentication
REST API built with Django REST Framework
Device management
Chat / LLM logic powered by LangChain
Document search and web search
File upload and processing (PDF, DOCX, TXT)

A Django web app where you keep a list of your devices, upload their manuals, and ask an AI assistant questions about them. The assistant answers from the device's manual first and falls back to a web search when the manual has no answer.


## Features

- **Accounts**: registration and login with django-allauth, optional Google account linking
- **Device management**: add, edit and delete devices (name, model, serial number, start date); the app shows how many days a device has been in use
- **Manuals**: attach a PDF, DOCX or TXT manual to a device; it is processed automatically for search
- **Chat per device**: ask questions about a specific device, the assistant sees the last 10 messages of the dialog
- **Manual-first answers**: relevant manual fragments are retrieved first, web search (Tavily) is used only if the manual does not contain a direct answer
- **REST API**: device endpoints built with Django REST Framework

## How the assistant works

1. **Upload**: the manual is loaded (PyPDF for PDF, Unstructured for DOCX, plain text for TXT).
2. **Chunking**: the text is split into chunks of 500 characters with 100 characters of overlap.
3. **Embeddings**: each chunk is embedded with `sentence-transformers/all-MiniLM-L6-v2`.
4. **Storage**: every device gets its own FAISS index in `vector_db/device_<id>`.
5. **Question**: the 5 most similar chunks are retrieved from the device's index.
6. **Check**: Gemini decides whether those chunks contain a direct answer to the question.
7. **Fallback**: if they do not (or the device has no manual), the app searches the web with Tavily using the device model and the question.
8. **Answer**: Gemini 2.5 Flash gets the dialog history, manual context and web context, and replies briefly. If there is no reliable information, it says so.

## Tech stack

| Part | Technology |
|---|---|
| Backend | Python, Django, Django REST Framework |
| Auth | django-allauth (Google OAuth) |
| LLM | Google Gemini 2.5 Flash via `langchain-google-genai` |
| RAG | LangChain, FAISS, HuggingFace embeddings |
| Web search | Tavily |
| Frontend | Django templates, vanilla JavaScript and CSS |

## Run locally

```bash
git clone <repo_url>
cd <project_folder>
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file (or set environment variables):

```
SECRET_KEY=your_secret_key
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Set up the database in `settings.py`. Then:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/auth/

Google API key: [Google AI Studio](https://aistudio.google.com/). Tavily API key: [tavily.com](https://tavily.com/).

## Notes

- This is a learning project: expect rough edges.
Python
Django
Django REST Framework
django-allauth
LangChain
FAISS
HuggingFace / Google GenAI
