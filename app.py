from flask import Flask, render_template, request, jsonify
from chatbot import CollegeBot

app = Flask(__name__)
bot = CollegeBot()


@app.route("/")
def home():
    return render_template("index.html", college_name=bot.college["name"])


@app.route("/suggestions")
def suggestions():
    return jsonify(bot.suggestions)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "")
    reply = bot.get_answer(user_message)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
