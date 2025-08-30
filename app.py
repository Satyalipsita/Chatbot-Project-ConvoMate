
from flask import Flask, render_template, request, jsonify
from difflib import SequenceMatcher
import json
import re
from datetime import datetime
import json
from difflib import SequenceMatcher

app = Flask(__name__)

# Load a tiny knowledge base (you can replace with your own Q&A)
with open("data/kb.json", "r", encoding="utf-8") as f:
    KB = json.load(f)

def similar(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def kb_answer(user_text: str):
    best = (0.0, None)
    for qa in KB:
        score = similar(user_text, qa["q"])
        if score > best[0]:
            best = (score, qa)
    if best[0] >= 0.6:
        return best[1]["a"]
    return None

def rule_based(user_text: str) -> str:
    t = user_text.strip().lower()

    # greetings
    if any(g in t for g in ["hello", "hi", "hey", "good morning", "good evening"]):
        return "Hi! 👋 I'm your Flask chatbot. How can I help you today?"

    # time/date
    if "time" in t and ("what" in t or "tell" in t):
        now = datetime.now().strftime("%H:%M")
        return f"The current time is {now}."

    if "date" in t and ("what" in t or "tell" in t):
        today = datetime.now().strftime("%Y-%m-%d")
        return f"Today's date is {today}."

    # simple FAQ intents
    if "your name" in t:
        return "I'm a simple Flask Chatbot 🤖—you can rename me in the code!"

    # fallback
    return ""  # empty means no rule matched

def sanitize_text(s: str) -> str:
    # basic input length & character limit
    s = re.sub(r"\s+", " ", s).strip()
    return s[:500]
with open('data/kb.json', 'r') as file:
    kb = json.load(file)

def get_best_match(user_input, kb):
    best_match = None
    highest_score = 0
    user_input = user_input.lower()

    for item in kb:
        question = item["q"].lower()
        score = SequenceMatcher(None, user_input, question).ratio()
        if score > highest_score and score > 0.5:  # Threshold of 0.5 for partial match
            highest_score = score
            best_match = item

    return best_match["a"] if best_match else "Sorry, I didn't understand. Please try again or visit driemspolytechnic.org."

# Example usage in your app
user_input = input("You: ")
response = get_best_match(user_input, kb)
print("Bot:", response)
@app.route("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def api_chat():
    data = request.get_json(silent=True) or {}
    msg = sanitize_text(data.get("message", ""))
    if not msg:
        return jsonify({"reply": "Please type something so I can help."})

    # 1) Try knowledge base
    ans = kb_answer(msg)
    if ans:
        return jsonify({"reply": ans})

    # 2) Try rules
    ans = rule_based(msg)
    if ans:
        return jsonify({"reply": ans})

    # 3) Fallback echo + guidance
    return jsonify({
        "reply": (
            "I'm not sure yet, but I'm learning! "
            "Try rephrasing your question or add it to data/kb.json so I can answer next time."
        )
    })

if __name__ == "__main__":
    # For dev only (use a real WSGI server like gunicorn in production)
    app.run(host="0.0.0.0", port=5000, debug=True)

