---
title: "Getting Started"
layout: default
parent: "Nehanda CLI"
nav_order: 1
---

# Getting Started with Nehanda CLI

Install **Nehanda CLI v2** (`@asobacloud/nehanda` v2.0.0), provision the Laya System-1 control plane, configure your inference provider, and run your first governed session.

> **v2 Active Surface:** `nehanda` (entry `v2/bin/cli.mjs`, or `NEHANDA_V2=1` with `bin/nehanda-ui.mjs`) is the active v2 product. Legacy v1 binaries (`ona`, `ona-code` → `bin/agent.mjs`) are **deprecated and sunsetting**.

## Requirements

- **Node.js**: v22.0.0 or higher
- **Python**: 3.10 or higher (for the Laya System-1 daemon)
- **SQLite**: Local SQLite runtime (`better-sqlite3` driver)
- **Terminal Emulator**: macOS Terminal, iTerm2, Windows Terminal, Ghostty, Alacritty, or any modern terminal emulator

## 1. Installation

### Option A: Global npm install (recommended)

```bash
npm install -g @asobacloud/nehanda
```

During install, `npm` executes `scripts/postinstall.mjs` to provision a dedicated Python virtual environment at `${NEHANDA_HOME:-~/.nehanda}/venv`, write the `.laya-ready` marker, and download the [Laya](https://huggingface.co/convaiinnovations/laya) System-1 decision checkpoint. Set `LAYA_FORCE_REPROVISION=1` if you ever need to force re-provisioning.

### Option B: From source

```bash
git clone https://github.com/AsobaCloud/nehanda-cli.git
cd nehanda-cli
npm install
```

## 2. Launching Nehanda v2

Launch the interactive Ink TUI from your target workspace:

```bash
# Active v2 entry point
nehanda

# Or directly from a source checkout
node /path/to/nehanda-cli/v2/bin/cli.mjs

# Or explicitly with NEHANDA_V2=1
NEHANDA_V2=1 node /path/to/nehanda-cli/bin/nehanda-ui.mjs
```

*(Deprecated v1 aliases `ona` and `ona-code` invoke `bin/agent.mjs` and are sunsetting.)*

On first startup, v2:
1. Verifies Laya readiness via `ensureLayaReady()` (`NEHANDA_HOME/.laya-ready` and `venv/bin/python`).
2. Resolves your workspace root via `git rev-parse --show-toplevel` (falling back to `cwd`).
3. Opens the local SQLite database at `~/.config/nehanda/ona-v2-session.db` (Schema v5, WAL mode).

## 3. Provider Setup

By default, v2 connects to Nehanda's OpenAI-compatible endpoint (`https://nehanda-ml.asoba.co/v1`, overridable via `NEHANDA_BASE_URL` and `NEHANDA_API_KEY`).

You can also switch providers interactively with `/model`:

```
❯ /model

◆  Which provider?
│  ● OpenRouter
│  ○ Anthropic Claude
│  ○ Ollama (Local or LAN)
│  ○ LM Studio
│  ○ Nehanda Cloud
│  ○ Any OpenAI-compatible API
```

- **Read-Only Status:** Run `/config` to inspect the active provider, model, endpoint latency, and System-1 engine (`laya` or `kev-0.8b`).
- **Local Inference:** For Ollama (`http://localhost:11434/v1`) or LM Studio (`http://localhost:1234/v1`), select the provider in `/model` or point `NEHANDA_BASE_URL` to your local server.

## 4. Sandbox Setup (OS-Primitives Confinement)

When execution checkers flag a command, the safety menu offers **[S] Run in OS Sandbox** using a disposable, credential-filtered project snapshot:

- **macOS:** Built-in Apple Seatbelt (`/usr/bin/sandbox-exec`).
- **Linux:** `bubblewrap` (`bwrap`):
  ```bash
  # Ubuntu/Debian
  sudo apt install bubblewrap
  ```

Network egress is blocked by default; export `NEHANDA_SANDBOX_ALLOWLIST="registry.npmjs.org,github.com"` to allow specific hosts via `NEHANDA_SANDBOX_PROXY_SOCKET`.

## 5. Your First v2 Task

Submit a read-only question in the TUI:

```
❯ Read package.json and summarize the active scripts and dependencies.
```

Submitting a task starts **Explore** with read-only tools (`Read`, `Glob`, `Grep`, `NotebookRead`) constrained to your workspace via `resolveWithinWorkspace`. The terminal displays the active phase, tool calls, and evidence-backed synthesis. Press `Esc` at any time to cancel cleanly and leave the run recoverable via `/resume` or `/retry`.

For governed code changes, the controller advances through the 11-phase SDLC state machine (`idle → explore → diagnose → create_issue → create_tests → planning → implement → verify → safety → confirm_fix → done`). See [SDLC Workflow](/nehanda-cli-sdlc) for the full contract.

## Next Steps

- [Core Concepts](/nehanda-cli-core-concepts) — System-1/System-2 cognition and Jev-Mem
- [Architecture](/nehanda-cli-architecture) — v2 boot chain, controller, and tool loop
- [Interactive TUI & Recovery](/nehanda-cli-repl) — `/resume`, `/retry`, `/commit`, `/done`, and `Esc`
- [Diagnostics & Runbooks](/nehanda-cli-diagnostics) — Laya daemon health checks and SQLite queries
