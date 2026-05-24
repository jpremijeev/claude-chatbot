import os
import json
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a helpful, friendly assistant named Aria.
You're concise, warm, and always honest. If you don't know something, say so."""

def save_history(messages, session_id):
    os.makedirs("history", exist_ok=True)
    filepath = f"history/{session_id}.json"
    with open(filepath, "w") as f:
        json.dump({"session_id": session_id, "messages": messages}, f, indent=2)
    print(f"\n💾 Chat saved to {filepath}")

def chat():
    session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("\n🤖 Aria is ready! (type 'quit' to exit, 'save' to save history)\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue
        if user_input.lower() == "quit":
            save_history(messages, session_id)
            break
        if user_input.lower() == "save":
            save_history(messages, session_id)
            continue

        messages.append({"role": "user", "content": user_input})

        print("Aria: ", end="", flush=True)
        full_response = ""

        stream = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            stream=True,
        )

        for chunk in stream:
            text = chunk.choices[0].delta.content or ""
            print(text, end="", flush=True)
            full_response += text

        print()
        messages.append({"role": "assistant", "content": full_response})

if __name__ == "__main__":
    chat()