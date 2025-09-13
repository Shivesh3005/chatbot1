from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# FAQs load karna
with open("faqs.json", "r") as f:
    faqs = json.load(f)

# Simple function for response
def get_answer(user_input):
    user_input = user_input.lower()
    for question, answer in faqs.items():
        if question in user_input:
            return answer
    return "Sorry, I don't have info about that. Please ask seniors or faculty."

# Homepage route
@app.route("/")
def index():
    return render_template("index.html")

# Chatbot route (for JS fetch API)
@app.route("/get_response", methods=["POST"])
def get_response():
    user_msg = request.json.get("message", "").lower()
    response = get_answer(user_msg)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)