# Local LLM Chat

A minimal Python project that uses a local LLM via LM Studio. **Works entirely offline** — no API keys, no internet required.

## Prerequisites

- [LM Studio](https://lmstudio.ai) installed and running
- A model loaded (e.g. `qwen/qwen3-1.7b`)
- Python 3.9+

No pip packages needed — uses only Python standard library (`urllib`, `json`).

## Quick Start

1. Make sure LM Studio is running with the server started (`lms server start`)
2. Make sure a model is loaded (`lms load qwen/qwen3-1.7b`)
3. Run the chatbot:

```bash
python3 chat.py
```

## Examples

```bash
# Summarize text
python3 examples/summarize.py

# Code review
python3 examples/code_review.py

# Translate text
python3 examples/translate.py
```

## How It Works

All scripts talk to `http://localhost:1234/v1/chat/completions` — the OpenAI-compatible API that LM Studio exposes locally. No external dependencies needed.

## Using a Different Model

Change the `MODEL` variable at the top of any script to match your loaded model:

```python
MODEL = "meta-llama/llama-3.1-8b"
```
