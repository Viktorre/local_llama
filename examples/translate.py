"""
Example: Translate text between languages using the local LLM.
Works entirely offline.

Usage:
    python3 examples/translate.py
"""

import urllib.request
import json

API_URL = "http://localhost:1234/v1/chat/completions"
MODEL = "qwen/qwen3-1.7b"


def translate(text: str, target_language: str) -> str:
    payload = json.dumps({
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": f"Translate the following text to {target_language}. Only output the translation.",
            },
            {"role": "user", "content": text},
        ],
        "temperature": 0.3,
    }).encode()

    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read())

    return data["choices"][0]["message"]["content"].strip()


if __name__ == "__main__":
    text = "The weather is beautiful today. Let's go for a walk in the park."

    print("🌍 Translating...\n")
    print(f"English: {text}\n")

    for lang in ["German", "Spanish", "Japanese"]:
        result = translate(text, lang)
        print(f"{lang}: {result}")
