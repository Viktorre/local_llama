"""
Example: Summarize text using the local LLM.
Works entirely offline.

Usage:
    python3 examples/summarize.py
"""

import urllib.request
import json

API_URL = "http://localhost:1234/v1/chat/completions"
MODEL = "qwen/qwen3-1.7b"

TEXT = """
Python is a high-level, general-purpose programming language. Its design philosophy
emphasizes code readability with the use of significant indentation. Python is
dynamically typed and garbage-collected. It supports multiple programming paradigms,
including structured, object-oriented and functional programming. It was created by
Guido van Rossum and first released in 1991. Python consistently ranks as one of the
most popular programming languages.
"""


def summarize(text: str) -> str:
    payload = json.dumps({
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "Summarize the following text in one sentence."},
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
    print("📝 Summarizing text...\n")
    print(f"Input:\n{TEXT.strip()}\n")
    summary = summarize(TEXT)
    print(f"Summary:\n{summary}")
