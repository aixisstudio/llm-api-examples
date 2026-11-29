"""Anthropic tool use: the model returns tool_use blocks, you reply with tool_result.

pip install anthropic
export ANTHROPIC_API_KEY=...  ANTHROPIC_MODEL=...
"""
import os

import anthropic

client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL"]

TOOLS = [{
    "name": "add",
    "description": "Add two numbers",
    "input_schema": {
        "type": "object",
        "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
        "required": ["a", "b"],
    },
}]

messages = [{"role": "user", "content": "What is 19.5 plus 22.25?"}]
resp = client.messages.create(model=MODEL, max_tokens=1024, tools=TOOLS, messages=messages)

if resp.stop_reason == "tool_use":
    messages.append({"role": "assistant", "content": resp.content})
    results = []
    for block in resp.content:
        if block.type == "tool_use":
            out = block.input["a"] + block.input["b"]
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": str(out)})
    messages.append({"role": "user", "content": results})
    final = client.messages.create(model=MODEL, max_tokens=1024, tools=TOOLS, messages=messages)
    print(final.content[0].text)
else:
    print(resp.content[0].text)
