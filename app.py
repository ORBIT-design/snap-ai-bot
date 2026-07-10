
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Snap AI Bot is running 🚀"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = data.get("message", "")

    reply = f"You said: {message}"

    return jsonify({
        "reply": reply
    })

if __name__ == "__main__":
    app.run(debug=True)
