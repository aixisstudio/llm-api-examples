"""OpenAI chat: basic and streaming, with retry on transient errors.

pip install openai
export OPENAI_API_KEY=...  OPENAI_MODEL=<model name from your dashboard>
python openai_chat.py "Explain TCP in one sentence" [--stream]
"""
import os
import sys

from openai import APIConnectionError, OpenAI, RateLimitError

client = OpenAI(max_retries=3)  # SDK retries 429/5xx with backoff
MODEL = os.environ["OPENAI_MODEL"]


def ask(prompt: str) -> str:
    resp = client.chat.completions.create(
        model=MODEL, messages=[{"role": "user", "content": prompt}])
    return resp.choices[0].message.content


def ask_stream(prompt: str) -> None:
    stream = client.chat.completions.create(
        model=MODEL, messages=[{"role": "user", "content": prompt}], stream=True)
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


if __name__ == "__main__":
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Say hello"
    try:
        ask_stream(prompt) if "--stream" in sys.argv else print(ask(prompt))
    except RateLimitError:
        sys.exit("Rate limited or out of quota: check your plan and usage")
    except APIConnectionError as e:
        sys.exit(f"Network error: {e}")
