# Meski's gift site — Python backend

A Flask app that serves the tribute page and adds a guestbook so Meski can
leave a message back for you.

## Run it

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## What's inside

```
app.py                 Flask app: serves the page + guestbook API
templates/index.html   The site itself
static/assets/         Her photos and videos
data/guestbook.json    Created automatically once someone posts a message
```

## Guestbook API

- `GET /api/guestbook` — returns all messages as JSON
- `POST /api/guestbook` — add a message, body: `{"name": "...", "message": "..."}`

No database needed — messages live in `data/guestbook.json`, which is created
the first time someone posts.

## Putting it online (so she can actually visit it)

Right now this only runs on your own machine. To share it as a real link:

- **Render.com** or **Railway.app** — both have free tiers, connect a GitHub
  repo of this folder, set the start command to `python app.py`, done.
- **PythonAnywhere** — free tier, good for small Flask apps, no credit card.

Whichever you pick, just make sure `debug=True` is turned off in `app.py`
before it goes live (change it to `debug=False`).
