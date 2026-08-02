"""
Backend for Meski's gift site.

Serves the tribute page (templates/index.html) and its photo/video assets
(static/assets/...), and powers a small guestbook so she can leave a message
back for you. Messages are stored in data/guestbook.json — no database setup
needed.

Run:
    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000 in a browser.
"""

import json
import os
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATA_FILE = os.path.join(DATA_DIR, "guestbook.json")

MAX_NAME_LEN = 40
MAX_MESSAGE_LEN = 500

app = Flask(
    __name__,
    static_folder="static",
    static_url_path="",  # so static/assets/photo-01.jpg -> /assets/photo-01.jpg
    template_folder="templates",
)


def load_messages():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_messages(messages):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/guestbook", methods=["GET"])
def get_guestbook():
    return jsonify(load_messages())


@app.route("/api/guestbook", methods=["POST"])
def post_guestbook():
    payload = request.get_json(silent=True) or {}

    name = (payload.get("name") or "Meski").strip()[:MAX_NAME_LEN]
    message = (payload.get("message") or "").strip()[:MAX_MESSAGE_LEN]

    if not message:
        return jsonify({"error": "Message cannot be empty."}), 400

    messages = load_messages()
    messages.append(
        {
            "name": name,
            "message": message,
            "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        }
    )
    save_messages(messages)

    return jsonify({"ok": True}), 201


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
