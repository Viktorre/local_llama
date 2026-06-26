"""
Example: Simple code review using the local LLM.
Works entirely offline.

Usage:
    python3 examples/code_review.py
"""

import urllib.request
import json

API_URL = "http://localhost:1234/v1/chat/completions"
MODEL = "qwen/qwen3-1.7b"

CODE = """
def get_user(id):
    users = load_all_users()
    for user in users:
        if user['id'] == id:
            return user
    return None
"""


def review_code(code: str) -> str:
    payload = json.dumps({
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": "You are a code reviewer. Point out issues and suggest improvements. Be brief.",
            },
            {"role": "user", "content": f"Review this code:\n```python\n{code}\n```"},
        ],
        "temperature": 0.4,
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
    print("🔍 Reviewing code...\n")
    print(f"Code:\n{CODE}")
    review = review_code(CODE)
    print(f"Review:\n{review}")
