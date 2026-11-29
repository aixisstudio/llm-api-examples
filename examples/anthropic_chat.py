"""Anthropic Messages API: basic and streaming.

pip install anthropic
export ANTHROPIC_API_KEY=...  ANTHROPIC_MODEL=<model name from the docs>
python anthropic_chat.py "Explain TCP in one sentence" [--stream]
"""
import os
import sys

import anthropic

client = anthropic.Anthropic(max_retries=3)
MODEL = os.environ["ANTHROPIC_MODEL"]


def ask(prompt: str) -> str:
    msg = client.messages.create(
        model=MODEL, max_tokens=1024,  # max_tokens is required
        messages=[{"role": "user", "content": prompt}])
    return msg.content[0].text


def ask_stream(prompt: str) -> None:
    with client.messages.stream(
            model=MODEL, max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
    print()


if __name__ == "__main__":
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Say hello"
    try:
        ask_stream(prompt) if "--stream" in sys.argv else print(ask(prompt))
    except anthropic.RateLimitError:
        sys.exit("Rate limited: slow down or raise your limits")
    except anthropic.APIConnectionError as e:
        sys.exit(f"Network error: {e}")
