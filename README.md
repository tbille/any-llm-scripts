# any-llm script demos

This folder contains small Python demo scripts that call models through `any-llm-sdk`.

Set `ANY_LLM_PLATFORM_URL` before running scripts:

```bash
export ANY_LLM_PLATFORM_URL='http://localhost:8100/api/v1'
```

## Prerequisites

- Python 3.11+
- `uv` installed
- Required API keys in your environment (depending on provider)

## Quick start

Run a script using currently installed dependencies:

```bash
uv run python conversation.py
```

## Use a local repo or GitHub branch for any-llm-sdk

If you want to test a local checkout:

```bash
uv add "any-llm-sdk[platform,llamafile] @ file:///path/to/any-llm-sdk"
```

If you want to test a GitHub branch:

```bash
uv add "any-llm-sdk[platform,llamafile] @ git+https://github.com/mozilla-ai/any-llm-sdk.git@my-feature-branch"
```

If you want to test a branch from a fork:

```bash
uv add "any-llm-sdk[platform,llamafile] @ git+https://github.com/your-org/any-llm-sdk.git@my-feature-branch"
```

Then run any script with `uv run`.

## Available scripts

- `conversation.py`
- `conversation_multi_span.py`
- `conversation_openai_multi_span.py`
