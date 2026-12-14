
from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        if not data or "message" not in data:
            return jsonify({"error": "Please enter a message."}), 400

        user_message = data["message"].strip()

        if not user_message:
            return jsonify({"error": "Message cannot be empty."}), 400

        bot_response = get_response(user_message)

        return jsonify({"response": bot_response})

    except Exception as error:
        print("Application error:", error)
        return jsonify({"error": "Something went wrong."}), 500


if __name__ == "__main__":
    print("Starting University Chatbot...")
    app.run(debug=False)
