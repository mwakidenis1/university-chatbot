import base64
import io
import math
import os
import struct
import uuid
import wave
from datetime import datetime, timezone

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_from_directory,
    url_for,
)
from werkzeug.utils import secure_filename

from think import think
from database import get_knowledge_entries

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_AUDIO = {"audio/webm", "audio/ogg", "audio/wav", "audio/mp3", "audio/m4a"}
ALLOWED_IMAGE = {"image/png", "image/jpeg", "image/gif", "image/webp", "image/svg+xml"}
ALLOWED_DOC = {"application/pdf", "text/plain"}
ALLOWED_MIMES = ALLOWED_AUDIO | ALLOWED_IMAGE | ALLOWED_DOC

MAX_BYTES = {
    "audio/webm": 5 * 1024 * 1024,
    "audio/ogg": 5 * 1024 * 1024,
    "audio/wav": 10 * 1024 * 1024,
    "audio/mp3": 10 * 1024 * 1024,
    "audio/m4a": 10 * 1024 * 1024,
    "image/png": 8 * 1024 * 1024,
    "image/jpeg": 8 * 1024 * 1024,
    "image/gif": 8 * 1024 * 1024,
    "image/webp": 8 * 1024 * 1024,
    "image/svg+xml": 2 * 1024 * 1024,
    "application/pdf": 15 * 1024 * 1024,
    "text/plain": 2 * 1024 * 1024,
}

DEFAULT_MAX_BYTES = 10 * 1024 * 1024


def _storage_key(filename: str) -> str:
    return f"{uuid.uuid4().hex}_{secure_filename(filename)}"


def _file_path(key: str) -> str:
    return os.path.join(UPLOAD_FOLDER, key)


def _validate_file(file_storage) -> tuple:
    mime = (file_storage.mimetype or "").lower()
    if mime not in ALLOWED_MIMES:
        return None, {
            "error": f"Unsupported file type: {mime}",
            "code": "unsupported_mime",
        }, 415
    file_storage.seek(0, os.SEEK_END)
    size = file_storage.tell()
    file_storage.seek(0)
    limit = MAX_BYTES.get(mime, DEFAULT_MAX_BYTES)
    if size > limit:
        return None, {
            "error": f"File too large: {size} bytes, limit {limit} bytes.",
            "code": "file_too_large",
        }, 413
    if size == 0:
        return None, {"error": "Empty file.", "code": "empty_file"}, 400
    return {"mime": mime, "size": size}, None, None


def _generate_wave_audio(text: str, sample_rate: int = 16000) -> bytes:
    """Placeholder TTS: synthesizes a simple tone-burst waveform per word.
    Real TTS can be swapped here without changing the API contract."""
    words = max(1, len(text.split()))
    duration = min(max(words * 0.18, 0.6), 6.0)
    frames = int(sample_rate * duration)
    amplitude = 0.18
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        for i in range(frames):
            t = i / sample_rate
            freq = 220 + (i % 400)
            env = math.exp(-t / max(duration, 0.01))
            value = int(amplitude * env * 32767 * math.sin(2 * math.pi * freq * t))
            buf.write(struct.pack("<h", value))
    return buf.getvalue()


def _error_payload(response, intent, clarity):
    return {
        "response": response,
        "intent": intent,
        "confidence": 0.0,
        "corrected": None,
        "suggestions": ["BSc programmes", "Fees", "Next intake"],
        "clarity": clarity,
    }


def _parse_context(raw) -> list:
    if raw is None:
        return []
    if isinstance(raw, str):
        import json

        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            return []
    else:
        parsed = raw
    if not isinstance(parsed, list) or len(parsed) > 8:
        return None
    for turn in parsed:
        if (
            not isinstance(turn, dict)
            or turn.get("role") not in {"user", "assistant"}
            or not isinstance(turn.get("content"), str)
            or len(turn["content"]) > 300
        ):
            return None
    return parsed


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/message")
def message():
    parts = []
    text = ""
    context = []

    if request.content_type and "multipart/form-data" in request.content_type:
        text = request.form.get("message", "") or ""
        context_raw = request.form.get("context", "[]")
        context = _parse_context(context_raw)
        if context is None:
            return jsonify(
                _error_payload(
                    "Conversation context must contain at most 8 valid messages.",
                    "invalid_context",
                    "Please clear the chat or send fewer previous messages.",
                )
            ), 400

        files = request.files.getlist("files")
        for fs in files:
            info, err, code = _validate_file(fs)
            if err:
                return jsonify(
                    _error_payload(
                        err["error"],
                        err["code"],
                        "Please upload a supported file within the size limit.",
                    )
                ), code
            key = _storage_key(fs.filename)
            fs.save(_file_path(key))
            parts.append(
                {
                    "type": "attachment",
                    "key": key,
                    "filename": fs.filename,
                    "mime": info["mime"],
                    "size": info["size"],
                    "uploaded_at": datetime.now(timezone.utc).isoformat(),
                }
            )
    else:
        payload = request.get_json(silent=True)
        if payload is None:
            payload = request.form
        if not hasattr(payload, "get"):
            return jsonify(
                _error_payload(
                    "Please send a message as form data or JSON.",
                    "invalid_input",
                    "What would you like to ask?",
                )
            ), 400
        text = payload.get("message", "")
        if not isinstance(text, str) or not text.strip():
            return jsonify(
                _error_payload(
                    "Please enter a message.",
                    "empty_message",
                    "What would you like to know about MUST?",
                )
            ), 400
        context_raw = payload.get("context", [])
        context = _parse_context(context_raw)
        if context is None:
            return jsonify(
                _error_payload(
                    "Conversation context must contain at most 8 valid messages.",
                    "invalid_context",
                    "Please clear the chat or send fewer previous messages.",
                )
            ), 400

    if not text.strip() and not parts:
        return jsonify(
            _error_payload(
                "Please enter a message or attach a file.",
                "empty_message",
                "What would you like to know about MUST?",
            )
        ), 400

    result = think(
        text.strip(),
        context=context,
        extra_entries=get_knowledge_entries(),
    )
    result["parts"] = parts
    result["widgets"] = _build_widgets(text, result)
    return jsonify(result)


def _build_widgets(message: str, result: dict) -> list:
    widgets = []
    lowered = message.lower()
    if any(k in lowered for k in ("date", "intake", "deadline", "when")):
        widgets.append(
            {
                "kind": "datepicker",
                "label": "Select date",
                "name": "selected_date",
                "placeholder": "YYYY-MM-DD",
            }
        )
    if any(k in lowered for k in ("apply", "admission", "form")):
        widgets.append(
            {
                "kind": "form",
                "label": "Application form",
                "name": "application_form",
                "fields": [
                    {"name": "full_name", "label": "Full name", "type": "text"},
                    {"name": "email", "label": "Email", "type": "email"},
                    {"name": "programme", "label": "Programme", "type": "select", "options": ["BSc Computer Science", "MSc Computer Science", "Diploma in IT"]},
                ],
            }
        )
    if result.get("intent") in {"clarification", "empty_message"}:
        widgets.append(
            {
                "kind": "minichat",
                "label": "Quick topics",
                "name": "quick_topics",
                "options": [
                    "BSc programmes",
                    "Fees for BSc Computer Science",
                    "Next intake",
                    "MUST campuses",
                ],
            }
        )
    return widgets


@app.post("/upload")
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file provided.", "code": "no_file"}), 400
    fs = request.files["file"]
    info, err, code = _validate_file(fs)
    if err:
        return jsonify(err), code
    key = _storage_key(fs.filename)
    fs.save(_file_path(key))
    return jsonify(
        {
            "key": key,
            "filename": fs.filename,
            "mime": info["mime"],
            "size": info["size"],
            "url": url_for("serve_file", key=key, _external=True),
            "uploaded_at": datetime.now(timezone.utc).isoformat(),
        }
    )


@app.post("/tts")
def tts():
    payload = request.get_json(silent=True) or {}
    text = payload.get("text", "")
    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "No text provided.", "code": "no_text"}), 400
    audio_bytes = _generate_wave_audio(text.strip())
    key = _storage_key("tts.wav")
    with open(_file_path(key), "wb") as f:
        f.write(audio_bytes)
    return jsonify(
        {
            "key": key,
            "mime": "audio/wav",
            "size": len(audio_bytes),
            "duration_ms": int(len(audio_bytes) / 16000 * 1000 / 2),
            "url": url_for("serve_file", key=key, _external=True),
            "transcript": text.strip(),
            "transcript_status": "synthesized",
        }
    )


@app.post("/stt")
def stt():
    if "audio" not in request.files:
        return jsonify({"error": "No audio provided.", "code": "no_audio"}), 400
    fs = request.files["audio"]
    info, err, code = _validate_file(fs)
    if err:
        return jsonify(err), code
    key = _storage_key(fs.filename)
    fs.save(_file_path(key))
    return jsonify(
        {
            "key": key,
            "filename": fs.filename,
            "mime": info["mime"],
            "size": info["size"],
            "url": url_for("serve_file", key=key, _external=True),
            "duration_ms": 0,
            "transcript": "",
            "transcript_status": "pending",
            "virus_scan": "pending",
        }
    )


@app.get("/files/<key>")
def serve_file(key):
    return send_from_directory(UPLOAD_FOLDER, key, as_attachment=False)


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify(
        _error_payload(
            "The request is too large.",
            "invalid_input",
            "Please shorten the message or use smaller attachments.",
        )
    ), 413


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG") == "1",
    )
