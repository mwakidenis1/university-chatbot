# University Chatbot | MUST

![University Chatbot screenshot](assets/screenshot.svg)

Flask-powered chatbot that answers questions about Meru University of Science and Technology using the MUST 2025-2026 prospectus. Assistant replies stream in progressively with a natural typing effect instead of appearing all at once.

## Prerequisites

- Python 3.10+
- `pip` and `venv`

## Install

```bash
cd "university chatbot"
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

![Chatbot running in browser](assets/20261220_013841.jpg)

## Configuration

Set these environment variables as needed:

| Variable | Default | Purpose |
|---|---|---|
| `PORT` | `5000` | Port Flask listens on |
| `FLASK_DEBUG` | `1` to enable | Set to `1` for debug mode |
| `DB_HOST` | `localhost` | MySQL host (optional knowledge source) |
| `DB_USER` | `root` | MySQL user |
| `DB_PASSWORD` | `` | MySQL password |
| `DB_NAME` | `university_chatbot` | MySQL database |
| `DB_PORT` | `3306` | MySQL port |

MySQL is optional. If it is unavailable, the chatbot falls back to the embedded prospectus knowledge base.

## API

`POST /message`  
Body: `{"message": "<text>", "context": [{"role": "user|assistant", "content": "<text>"}]}`

Returns the chatbot response with intent, confidence, corrections, suggestions, and clarity metadata.

## Streaming

Assistant replies render progressively in `static/chat.js` (`typeBubble`): 6-character chunks every 45ms, with a short pause after sentence-ending punctuation (`.`, `!`, `?`). Tune pacing via the `TYPE_CHUNK`, `TYPE_INTERVAL`, and `PAUSE_EXTRA` constants at the top of `static/chat.js`.

## Tests

```bash
python -m pytest tests/ -q
```
or
```bash
python -m unittest tests.test_app tests.test_chatbot -v
```

## Notes

- Answers are based on the supplied MUST 2025-2026 prospectus; they do not replace official advice. Confirm current fees, deadlines, and programme details with MUST.
- Follow-up questions can use chat context (up to 8 previous messages).
