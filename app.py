from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)

chat_history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    chat_history.append({"role": "user", "content": user_message})
    chat_history[:] = chat_history[-10:]  # limit history

    reply = get_response(user_message, chat_history)

    chat_history.append({"role": "assistant", "content": reply})

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
