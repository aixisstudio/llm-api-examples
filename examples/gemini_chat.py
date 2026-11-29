"""Google Gemini with the google-genai SDK: basic and streaming.

pip install google-genai
export GEMINI_API_KEY=...  GEMINI_MODEL=<model name from the docs>
python gemini_chat.py "Explain TCP in one sentence" [--stream]
"""
import os
import sys

from google import genai

client = genai.Client()  # reads GEMINI_API_KEY
MODEL = os.environ["GEMINI_MODEL"]

if __name__ == "__main__":
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Say hello"
    if "--stream" in sys.argv:
        for chunk in client.models.generate_content_stream(model=MODEL, contents=prompt):
            print(chunk.text or "", end="", flush=True)
        print()
    else:
        print(client.models.generate_content(model=MODEL, contents=prompt).text)
