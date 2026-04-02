from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)
url = "https://api.ocoolai.com/v1/chat/completions"

headers = {
    "Authorization": "Bearer sk-Bhn57q7i0mlihVBL2a60E543AcBd486cAaFbDa9fAcB5BdEb",
    "Content-Type": "application/json"
}
from flask import render_template

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/rewrite", methods=["POST"])
def rewrite():
    data = request.json
    text = data["text"]
    mode = data["mode"]

    if mode == "formal":
        system_prompt = "Rewrite the sentence in a formal and professional tone."
    elif mode == "casual":
        system_prompt = "Rewrite the sentence in a casual and friendly way."
    elif mode == "dating":
        system_prompt = "Rewrite the sentence to sound charming and flirty."
    elif mode == "twitter":
        system_prompt = "Rewrite the sentence like a viral tweet."
    else:
        system_prompt = "Rewrite the sentence naturally."

    payload = {
        "model": "gpt-5.4-mini",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ]
    }

    response = requests.post(url, headers=headers, json=payload)
    result = response.json()

    return jsonify({
        "result": result["choices"][0]["message"]["content"]
    })

if __name__ == "__main__":
    app.run(debug=True)