import os
import json
from datetime import datetime
from dotenv import load_dotenv
from flask import Flask, request, Response, send_from_directory
from groq import Groq

load_dotenv()

app = Flask(__name__, static_folder="static")
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a helpful, friendly assistant named Aria.
You're concise, warm, and always honest. If you don't know something, say so."""

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + data.get("messages", [])

    def generate():
        full_response = ""
        stream = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            stream=True,
        )
        for chunk in stream:
            text = chunk.choices[0].delta.content or ""
            if text:
                full_response += text
                yield f"data: {json.dumps({'text': text})}\n\n"

        session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        os.makedirs("history", exist_ok=True)
        with open(f"history/{session_id}.json", "w") as f:
            json.dump({"messages": messages + [{"role": "assistant", "content": full_response}]}, f, indent=2)

        yield f"data: {json.dumps({'done': True})}\n\n"

    return Response(generate(), mimetype="text/event-stream")

if __name__ == "__main__":
    app.run(debug=True, port=5000)