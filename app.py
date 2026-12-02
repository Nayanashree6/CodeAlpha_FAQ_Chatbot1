
from flask import Flask, render_template, request, jsonify
from chatbot import get_answer

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"answer": "Please enter a question."})

    answer = get_answer(user_message)

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
