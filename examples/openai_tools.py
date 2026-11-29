"""OpenAI function calling: the model asks, YOUR code executes, you return the result.

pip install openai
export OPENAI_API_KEY=...  OPENAI_MODEL=...
"""
import json
import os

from openai import OpenAI

client = OpenAI()
MODEL = os.environ["OPENAI_MODEL"]

TOOLS = [{
    "type": "function",
    "function": {
        "name": "add",
        "description": "Add two numbers",
        "parameters": {
            "type": "object",
            "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
            "required": ["a", "b"],
        },
    },
}]


def add(a: float, b: float) -> float:
    return a + b


messages = [{"role": "user", "content": "What is 19.5 plus 22.25?"}]
first = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
msg = first.choices[0].message

if msg.tool_calls:
    messages.append(msg)
    for call in msg.tool_calls:
        args = json.loads(call.function.arguments)  # validate in real code
        messages.append({"role": "tool", "tool_call_id": call.id,
                         "content": json.dumps(add(**args))})
    final = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    print(final.choices[0].message.content)
else:
    print(msg.content)
