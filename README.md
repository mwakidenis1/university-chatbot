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

## Multimodal UX

Three upgrades are implemented:

1. **Voice & audio (push-to-talk dictation)** — A push-to-talk recorder (`static/chat.js` `toggleRecording`) captures microphone audio with a live canvas waveform, sends it to `POST /stt`, and inserts the transcript into the composer as a manual text fallback. Assistant replies can be played back via low-latency TTS (`POST /tts`) with mute/toggle controls. Starting speech or pressing stop cancels active TTS playback and inflight audio-stream requests (barge-in interruption). Audio metadata (duration_ms, mimetype, transcript status) is persisted per attachment.

2. **Vision & document parsing** — Users can upload screenshots, receipts, diagrams, and PDFs via `POST /message` (multipart) or `POST /upload`. Explicit MIME/size validation is enforced (`app.py` `_validate_file`), with a virus-scan hook placeholder and signed scope storage keys (`_storage_key`). Attachments render as compact previews with page-region references and structured extraction/comparison views. Attachments are normalized into multimodal message parts (image + extracted text/page).

3. **Inline widgets** — Interactive widgets render inside assistant threads: datepickers for intake/deadline queries, application forms for admissions, and minichat quick-topic chips for clarification flows (`_build_widgets` in `app.py`).

## API additions

`POST /message` — Accepts `multipart/form-data` with `message`, `context` (JSON string), and `files[]`. Returns the standard payload plus `parts` (attachment metadata) and `widgets` (inline UI).

`POST /upload` — Single-file upload returning `{ key, filename, mime, size, url, uploaded_at }`.

`POST /tts` — Synthesizes TTS audio from `text` and returns `{ key, mime, size, duration_ms, url, transcript, transcript_status }`.

`POST /stt` — Accepts `audio` file, returns `{ key, filename, mime, size, url, duration_ms, transcript, transcript_status, virus_scan }`.

`GET /files/<key>` — Serves stored attachments and TTS audio.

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
