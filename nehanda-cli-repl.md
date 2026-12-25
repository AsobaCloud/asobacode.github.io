---
title: "Interactive TUI & Recovery"
layout: default
parent: "Nehanda CLI"
nav_order: 5
---

# Interactive TUI & Recovery

Nehanda CLI v2 mounts an [Ink](https://github.com/vadimdemedes/ink) terminal interface (`bin/nehanda-ui.mjs`) designed for checkpointed execution, live phase visibility, and clean recovery from interruptions.

## Launching the TUI

```bash
# Active v2 entry point
nehanda

# Direct checkout invocation
node /path/to/nehanda-cli/v2/bin/cli.mjs
```

*(Legacy v1 aliases `ona` and `ona-code` are deprecated.)*

## v2 Lifecycle & Recovery Commands

| Command | Description |
|---|---|
| `/resume [session-id]` | Restores the stored phase, original task, and collected evidence from `ona-v2-session.db` |
| `/retry` | Re-runs the last failed or interrupted step from durable state |
| `/commit` | Reviews and separately authorizes a scoped commit (`fix: <desc> (#<n>)`) in the `done` phase |
| `/done` | Records `reset_ack`, clears transient exploration state, and returns to `idle` while retaining durable Jev-Mem observations |
| `Esc` (key) | Cancels the current operation immediately via `AbortController` and leaves the run recoverable |

## Configuration & Inspection Commands

| Command | Description |
|---|---|
| `/help` | Lists all available commands and flags |
| `/model` | Launches the interactive provider and model configuration wizard |
| `/key <provider> [KEY]` | Saves or updates an API key with masked input and transcript redaction |
| `/config` | Read-only inspection of active provider, model, endpoint latency, and System-1 engine (`laya` / Nehanda Decision v1 `kev-0.8b`) |
| `/clear` | Clears the active conversation transcript |
| `/exit` | Gracefully closes the TUI |

## MCP Server Commands

| Command | Description |
|---|---|
| `/mcp status` | Displays registered MCP servers and transport commands |
| `/mcp list` | Connects to servers and lists discovered tool schemas |
| `/mcp reload [server]` | Invalidates tool caches and reconnects |
| `/mcp add <name> <cmd> [args...]` | Registers a new MCP server in `mcp.json` |
| `/mcp env <server>` | Lists environment variables for a server |
| `/mcp env <server> <KEY> <VALUE>` | Sets an environment variable (masked in output) |
| `/mcp env unset <server> <KEY>` | Removes an environment variable |

## TUI Process Legibility

- **Phase & Activity Display:** Shows the current SDLC phase (`explore`, `diagnose`, `planning`, `implement`, `verify`, `safety`, `confirm_fix`, `done`), completed messages, and operator approval prompts.
- **Tool Call Cards & Suffixes:** Displays structured tool invocations (`Read`, `Glob`, `Grep`, `Bash`, `NotebookExecute`) with line counts, character counts, and elapsed milliseconds.
- **Structured Tables:** JSON array payloads from ODSE telemetry or SQLite queries render as bounded box-drawing tables.
- **Interactive `BlockConfirmMenu`:** When `bashguard` flags a command, choose `[A]` Approve for Session, `[S]` Run in OS Sandbox (Seatbelt / `bwrap`), or `[C]` Cancel.
