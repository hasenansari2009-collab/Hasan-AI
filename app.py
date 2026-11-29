from flask import Flask, request, jsonify
from google import genai
import os

app = Flask(__name__)

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

@app.route("/")
def home():
    return "HASAN AI SERVER ONLINE"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Message required"}), 400

    prompt = (
        "You are HASAN AI. Reply naturally and briefly "
        "with an attitude and savage style, while staying respectful. "
        "User: " + message.strip()
    )

    models = [
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite"
    ]

    for model in models:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            if response.text:
                return jsonify({"reply": response.text})

        except Exception:
            app.logger.exception("Model failed: %s", model)

    return jsonify({
        "error": "HASAN AI is temporarily busy. Please try again."
    }), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
