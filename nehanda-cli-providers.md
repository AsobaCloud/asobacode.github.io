---
title: "Providers & System-1"
layout: default
parent: "Nehanda CLI"
nav_order: 7
---

# Providers & System-1 Engines

Nehanda CLI v2 separates **System-2** (the generative LLM used for reasoning, synthesis, and tool calling) from **System-1** (the non-autoregressive decision plane used for memory routing, sufficiency, and grounding).

---

## System-2: OpenAI-Compatible Provider (`v2/lib/providers/openai.mjs`)

In v2, `createOpenAICompatProvider` (`v2/lib/providers/openai.mjs`) connects to any OpenAI-compatible `/chat/completions` endpoint with Bearer auth:

- **Default endpoint:** `https://nehanda-ml.asoba.co/v1` (overridable via `NEHANDA_BASE_URL` and `NEHANDA_API_KEY`).
- **Token budgeting:** Defaults to `contextTokens = 32768`, `maxTokens = 4096`, `temperature = 0.2`, clamped via `clampMaxTokens` in `lib/openaiCompat.mjs` (`TOKEN_ESTIMATE_BUFFER = 2048`).
- **Normalized response:** Returns `{content, reasoning, toolCalls, completion, usage, error}` so the controller can log provider payloads and completion state separately.

### Interactive `/model` Wizard

Run `/model` in the TUI to switch between **Nehanda Cloud**, **OpenRouter**, **Anthropic Claude**, **Ollama**, **LM Studio**, **Zhipu AI**, or any custom OpenAI-compatible API:
- Discovers live models via `GET /models` (or `/api/tags` for Ollama).
- Isolates credentials per provider and masks keys during input and in SQLite logs.
- Use `/key <provider> [KEY]` as a direct shortcut and `/config` for read-only inspection.

---

## System-1: Laya vs. Nehanda Decision v1 (`#75`)

`lib/system1.mjs` (`applySystem1Engine`, `initSystem1Engine`) supports runtime and startup switching between two System-1 backends:

| Engine | Config Key | Transport | Notes |
|---|---|---|---|
| **Laya** *(default)* | `laya` | Shared Unix-socket daemon (`lib/laya_sidecar.mjs` → `lib/scripts/laya_worker.py`) | Requires `NEHANDA_HOME/.laya-ready` and `venv/bin/python`; loads both `english` and `multilingual` checkpoints (`ensureLayaReady`). |
| **[Nehanda Decision v1](https://huggingface.co/asoba/nehanda-decision-v1)** (`asoba/nehanda-decision-v1`) | `kev-0.8b` | HTTP `POST /v1/systemone` (`lib/kev.mjs`) | 0.8B open-weight decision model; uses `createKevPredict` and `probeKevServer` with `AbortSignal.timeout` (`coldTimeoutMs: 90000`, `timeoutMs: 3000`). Preflight-probed before persisting via `/config`. |

Both engines plug into `lib/laya.mjs` via `setLayaPredictOverride` / `clearLayaPredictOverride`, and `lib/settings.mjs` validates the `system1` configuration block (`engine`, `kevUrl`, `timeoutMs`, `coldTimeoutMs`) fail-loud.

---

## Provider Environment Variables

| Variable | Purpose | Default |
|---|---|---|
| `NEHANDA_BASE_URL` | Override System-2 model endpoint | `https://nehanda-ml.asoba.co/v1` |
| `NEHANDA_API_KEY` | Fallback API key when no stored agent key exists | `""` |
| `OPENROUTER_API_KEY` | OpenRouter API key | — |
| `ANTHROPIC_API_KEY` | Anthropic Claude API key | — |
| `ANTHROPIC_AUTH_TOKEN` | Anthropic OAuth bearer token | — |
| `OLLAMA_BASE_URL` | Custom Ollama host URL | `http://localhost:11434/v1` |
| `OPENAI_API_KEY` | Generic OpenAI-compatible API key | — |
| `OPENAI_BASE_URL` | Generic OpenAI-compatible base URL | — |
