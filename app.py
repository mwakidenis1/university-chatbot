import os

from flask import Flask, jsonify, render_template, request

from think import think
from database import get_knowledge_entries

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.get("/")
def home():
    return render_template("index.html")


def _error_payload(response, intent, clarity):
    return {
        "response": response,
        "intent": intent,
        "confidence": 0.0,
        "corrected": None,
        "suggestions": ["BSc programmes", "Fees", "Next intake"],
        "clarity": clarity,
    }


@app.post("/message")
def message():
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

    context = payload.get("context", [])
    if context is None:
        context = []
    if not isinstance(context, list) or len(context) > 8:
        return jsonify(
            _error_payload(
                "Conversation context must contain at most 8 messages.",
                "invalid_context",
                "Please clear the chat or send fewer previous messages.",
            )
        ), 400
    for turn in context:
        if (
            not isinstance(turn, dict)
            or turn.get("role") not in {"user", "assistant"}
            or not isinstance(turn.get("content"), str)
            or len(turn["content"]) > 300
        ):
            return jsonify(
                _error_payload(
                    "Conversation context contains an invalid message.",
                    "invalid_context",
                    "A context message needs a valid role and text.",
                )
            ), 400

    return jsonify(
        think(
            text.strip(),
            context=context,
            extra_entries=get_knowledge_entries(),
        )
    )


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify(
        _error_payload(
            "The request is too large.",
            "invalid_input",
            "Please shorten the message or clear the chat.",
        )
    ), 413


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG") == "1",
    )
