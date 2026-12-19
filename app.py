import os

from flask import Flask, jsonify, render_template, request

from chatbot import get_response

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/message")
def message():
    payload = request.get_json(silent=True)
    if payload is None:
        payload = request.form

    text = payload.get("message", "")
    if not isinstance(text, str) or not text.strip():
        return jsonify(error="Please enter a message."), 400

    return jsonify(response=get_response(text.strip()))


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG") == "1",
    )
