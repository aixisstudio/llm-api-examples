**English** | [Francais](README.fr.md) | [Espanol](README.es.md) | [Chinese](README.zh-CN.md) | [Japanese](README.ja.md) | [Russian](README.ru.md)

# LLM API Examples

Small, complete, copy-paste Python examples for the major LLM APIs: chat, streaming, tool calling and error handling. One file per concept, each standalone.

> Honesty note: the files are syntax-checked and follow each provider's documented SDK pattern, but they need your API key to run. SDKs change - if something breaks, check the provider docs for your installed version.

## Setup

```
python3 -m venv .venv && source .venv/bin/activate
pip install openai anthropic google-genai
```

Model names change often, so **examples read the model from an environment variable** instead of hardcoding one that may be retired. Take a current name from your provider's model list.

```
export OPENAI_API_KEY=...     OPENAI_MODEL=...
export ANTHROPIC_API_KEY=...  ANTHROPIC_MODEL=...
export GEMINI_API_KEY=...     GEMINI_MODEL=...
```

## The examples

| File | Provider | Shows |
|------|----------|-------|
| [`openai_chat.py`](examples/openai_chat.py) | OpenAI | basic call, streaming (`--stream`), retries, error handling |
| [`openai_tools.py`](examples/openai_tools.py) | OpenAI | function calling round trip |
| [`anthropic_chat.py`](examples/anthropic_chat.py) | Anthropic | Messages API, streaming helper, required `max_tokens` |
| [`anthropic_tools.py`](examples/anthropic_tools.py) | Anthropic | `tool_use` and `tool_result` round trip |
| [`gemini_chat.py`](examples/gemini_chat.py) | Google | google-genai client, streaming |

```
python examples/openai_chat.py "Explain TCP in one sentence" --stream
```

## Concepts compared

| Concept | OpenAI | Anthropic | Gemini |
|---------|--------|-----------|--------|
| Call | `client.chat.completions.create` (the newer Responses API also exists) | `client.messages.create` | `client.models.generate_content` |
| System prompt | message with role `system` | top-level `system` parameter | `config` with system instruction |
| Max output tokens | optional | **required** (`max_tokens`) | optional |
| Tool call result | role `tool` message | `tool_result` block in a user message | function response part |
| Streaming | `stream=True` | `messages.stream()` context manager | `generate_content_stream` |

## Tool calling in one paragraph

The model never runs your code. It returns a structured request ("call `add` with a=19.5, b=22.25"). **Your code validates the arguments, runs the function, and sends the result back**, then the model writes the final answer. Always validate arguments (the model can produce wrong types) and never pass model output to a shell or a database query unchecked.

## Production habits

| Habit | Why |
|-------|-----|
| Set timeouts and retries (SDKs retry 429 and 5xx with backoff) | providers have transient failures |
| Log token usage per request | cost is the surprise; usage fields are in every response |
| Cap `max_tokens` and loop iterations | a tool loop without a limit is a billing incident |
| Keep keys in env or a secret manager, never in code | leaked keys are scraped within minutes |
| Pin SDK versions | SDKs evolve quickly |
| Do not log full prompts containing user data | prompts are data |

## Cost sense

Cost scales with **input tokens plus output tokens**, and output is priced higher. Long system prompts and chat history are paid on every call. Cache static prefixes where the provider supports it, trim history, and use a small model for easy steps.

## Check what your app sends

Your code talks to a remote API with your data. [Wiretap](https://github.com/aixisstudio/Wiretap) shows which process connects to which host, so you can confirm that only the endpoints you expect receive traffic.

## Related from aiXis Studio

[llm-api-examples](https://github.com/aixisstudio/llm-api-examples) | [awesome-ai-agents](https://github.com/aixisstudio/awesome-ai-agents) | [ai-automation-tools](https://github.com/aixisstudio/ai-automation-tools) | [llm-app-gallery](https://github.com/aixisstudio/llm-app-gallery) | [awesome-local-llm](https://github.com/aixisstudio/awesome-local-llm) | **[Wiretap](https://github.com/aixisstudio/Wiretap)** - see what your apps send to these APIs.
