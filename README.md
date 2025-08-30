
# Flask Chatbot (Minimal)

A small, self-contained chatbot using Flask with a clean frontend.

## Quickstart
```bash
# 1) Create & activate a virtualenv (optional but recommended)
python -m venv .venv
.venv\Scripts\activate  # on Windows
source .venv/bin/activate # on macOS/Linux

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run
python app.py
# Open http://localhost:5000
```

## Teach the Bot
Add new Q&A pairs in `data/kb.json`:
```json
{ "q": "Your question here", "a": "Your answer here" }
```
The bot uses fuzzy matching to find the closest question.

## Notes
- For production, run with a WSGI server like gunicorn or waitress.
- You can connect a real NLP model (e.g., OpenAI API) inside `api_chat` where the fallback is.
