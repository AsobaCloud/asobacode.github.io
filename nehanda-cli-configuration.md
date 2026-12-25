---
title: "Configuration"
layout: default
parent: "Nehanda CLI"
nav_order: 13
---

# Configuration & Environment Variables

Nehanda CLI v2 uses `lib/settings.mjs` (`File > DB > Defaults`) with fail-loud validation, alongside environment variables for endpoints, Laya daemon transport, and paths.

---

## Settings Priority (`lib/settings.mjs`)

1. **Settings File / Runtime Updates** — `updateEffectiveSettings` / `/config` & `/model`
2. **Database Snapshot** — `settings_snapshot` table in `ona-v2-session.db`
3. **Built-in Defaults** — `DEFAULT_EFFECTIVE` (`system1` block: `engine: 'laya'`, `timeoutMs: 3000`, `coldTimeoutMs: 90000`)

---

## Environment Variables (v2)

| Variable | Default | Purpose |
|---|---|---|
| `NEHANDA_V2` | `'1'` (via `v2/bin/cli.mjs`) | Selects v2 mode and `ona-v2-session.db` |
| `NEHANDA_DIR` | `~/.config/nehanda` | Directory for `ona-v2-session.db` |
| `NEHANDA_HOME` | `~/.nehanda` | Directory for Laya `venv` and `.laya-ready` marker |
| `NEHANDA_BASE_URL` | `https://nehanda-ml.asoba.co/v1` | Override System-2 OpenAI-compatible base URL |
| `NEHANDA_API_KEY` | `""` | Fallback API key when no stored agent key exists |
| `NEHANDA_PYTHON_BIN` | — | Override Python binary for Python-invoking modules |
| `LAYA_PYTHON` | `${NEHANDA_HOME}/venv/bin/python` | Override Python interpreter for Laya worker |
| `LAYA_TRANSPORT` | Unix socket daemon (`SOCK_TRANSPORT`) | Set `stdio` to force per-process stdio child |
| `LAYA_SOCKET` | `os.tmpdir()/laya-<sha256(NEHANDA_HOME)[0:12]>.sock` | Override Laya Unix-socket daemon path |
| `LAYA_TIMEOUT_MS` | `3000` | Base per-request Laya sidecar timeout (ms) |
| `LAYA_FORCE_REPROVISION` | unset | Forces `scripts/postinstall.mjs` to re-provision Laya venv |
| `LAYA_SINGLE_WINDOW_TOKENS` | `8192` | Worker single-window token limit |
| `LAYA_MAX_BATCH` | `8` | Worker max batch size |
| `NEHANDA_SANDBOX_ALLOWLIST` | unset | Comma-separated hostnames allowed from OS sandbox |

*(Legacy v1 variables such as `AGENT_SDLC_DB` and `SDLC_DISABLE_ALL_HOOKS` belong to v1 hook machinery; `V2_MODEL` / `V2_BASE_URL` / `V2_API_KEY` exist only in unused `v2/app.mjs` scaffolding.)*

---

## Key System-1 & Retrieval Thresholds

| Constant | Value | Module | Meaning |
|---|---|---|---|
| `THETA_ACT` | `0.45` | `lib/jev_read.mjs` | Minimum routing probability for a graph view |
| `THETA_SUFF` | `0.6` | `lib/jev_read.mjs` | Evidence sufficiency stop threshold |
| `THETA_CONT` | `0.45` | `lib/jev_read.mjs` | Missing/contradiction & utility cutoff |
| `DEFAULT_BUDGET` | `12` | `lib/jev_read.mjs` | Graph expansion budget |
| `BEAM_W` / `MAX_DEPTH` / `TOP_K_EVIDENCE` | `4` / `3` / `6` | `lib/jev_read.mjs` | Beam width, max hops, top-K evidence |
| `THETA_REL` / `KW_CANDIDATES` | `0.55` / `8` | `lib/jev_write.mjs` | Edge insertion cutoff & candidate cap |
| `MIN_BRANCH_COVERAGE` | `70` | `v2/lib/execution/verification.mjs` | Required changed-production branch coverage (%) |
| `MAX_RESTARTS` | `3` | `lib/laya_sidecar.mjs` | Max Laya daemon restarts before reset on healthy pass |
