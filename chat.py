"""
Interactive terminal chatbot using a local LLM via LM Studio.
Works entirely offline — just needs LM Studio running with a model loaded.

Usage:
    python3 chat.py
"""

import urllib.request
import json

API_URL = "http://localhost:1234/v1/chat/completions"
MODEL = "llama3.2"


def chat_completion(messages: list[dict]) -> str:
    """Send messages to the local LLM and return the response."""
    payload = json.dumps({
        "model": MODEL,
        "messages": messages,
        "temperature": 0.7,
    }).encode()

    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read())

    return data["choices"][0]["message"]["content"]


def main():
    print(f"💬 Local Chatbot (model: {MODEL})")
    print("Type 'quit' to exit.\n")

    messages = [
        {"role": "system", "content": "You are a helpful assistant. Keep answers concise."}
    ]

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Bye!")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            reply = chat_completion(messages)
            # Strip leading whitespace/newlines that some models add
            reply = reply.strip()
            print(f"AI: {reply}\n")
            messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            print(f"Error: {e}")
            print("Make sure LM Studio is running with a model loaded.\n")
            messages.pop()  # remove failed user message


if __name__ == "__main__":
    main()
