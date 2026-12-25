---
title: "Nehanda CLI"
layout: default
---

<div class="page-header">
  <h1>Nehanda CLI</h1>
  <div class="version-badge">
    <span class="version-label">Version</span>
    <span class="version-value">2.0.0</span>
    <span class="version-separator">|</span>
    <span class="version-label">License</span>
    <span class="version-value">AGPL-3.0</span>
    <span class="version-separator">|</span>
    <span class="version-label">Repo</span>
    <a href="https://github.com/AsobaCloud/nehanda-cli" class="version-value" target="_blank">GitHub →</a>
  </div>
</div>

<div class="quick-start-section">
  <a href="{{ site.baseurl }}/nehanda-cli-getting-started" class="quick-start-button">
    Get Started →
  </a>
  <p class="quick-start-subtext">
    An agentic terminal TUI and governed SDLC harness (<code>@asobacloud/nehanda</code> v2.0.0) for energy systems research and software development. Powered by a dual-process System-1/System-2 architecture, an 11-phase deterministic SDLC controller (<code>v2/lib/controller.mjs</code>), OS-primitives sandbox confinement, ODSE multi-OEM telemetry normalization, and a local SQLite audit trail (<code>~/.config/nehanda/ona-v2-session.db</code>, Schema v5).
  </p>
</div>

> **v2 is the active product:** All active development targets **v2** (`nehanda` / `v2/bin/cli.mjs` / `NEHANDA_V2=1`). Legacy v1 (`bin/agent.mjs`, `ona`, `ona-code`, `lib/orchestrate.mjs`) is sunsetting.

## Explore the Documentation

| Quadrant | Focus | Start Here |
|---|---|---|
| **Tutorials** | Install, provision Laya, and run your first task | [Getting Started](/nehanda-cli-getting-started) |
| **Core Concepts** | System-1/System-2 cognition, Jev-Mem, v2 architecture, 11-phase SDLC | [Core Concepts](/nehanda-cli-core-concepts) · [Architecture](/nehanda-cli-architecture) · [SDLC Workflow](/nehanda-cli-sdlc) |
| **Guides & Workflows** | Interactive recovery, pipe mode, providers & `kev-0.8b`, MCP/ODSE, hooks | [Interactive TUI & Recovery](/nehanda-cli-repl) · [Providers & System-1](/nehanda-cli-providers) · [MCP & ODSE](/nehanda-cli-mcp) |
| **Operations & Runbooks** | Laya daemon health checks, SQLite diagnostics, L0–L5 model evaluation | [Diagnostics & Runbooks](/nehanda-cli-diagnostics) · [Model Evaluation](/nehanda-cli-evaluation) |
| **Reference** | Built-in tools, permissions & sandbox, env vars, Schema v5 & `v2_*` events | [Built-in Tools](/nehanda-cli-tools) · [Permissions & Sandbox](/nehanda-cli-permissions) · [Configuration](/nehanda-cli-configuration) · [Database & Events](/nehanda-cli-database) |

## Key Capabilities in v2

- **One Model, One Tool Loop (`v2/lib/loop.mjs`):** Native OpenAI-compatible tool calling (`v2/lib/providers/openai.mjs`) with deterministic stagnation recovery, cancellation checks (`Esc`), and checkpointed state.
- **Dual-Process System-1 Control Plane:** Routes typed decisions (`noul`, `choice`) through the shared [Laya](https://huggingface.co/convaiinnovations/laya) Unix-socket daemon or [Nehanda Decision v1](https://huggingface.co/asoba/nehanda-decision-v1) (`asoba/nehanda-decision-v1`, configured as `kev-0.8b` in `lib/system1.mjs`), keeping session history and Jev-Mem strictly separated.
- **Deterministic 11-Phase SDLC (`v2/lib/workflow/machine.mjs`):** Enforces `idle → explore → diagnose → create_issue → create_tests → planning → implement → verify → safety → confirm_fix → done` with dual-gate sufficiency/grounding checks, JUnit/LCOV evidence binding, and ≥ 70% changed-production branch coverage.
- **Permission & Sandbox Boundary:** Phase-scoped tool admission (`v2/lib/execution/permissions.mjs`), symlink-canonical path containment (`resolveWithinWorkspace`), and OS-primitives sandboxing (macOS Seatbelt / Linux `bwrap`).
- **ODSE Energy Normalization:** `lib/energy-middleware.mjs` normalizes MCP telemetry across 20+ solar/BESS/wind OEMs to [ODS-E](https://opendataschema.energy).
- **Local SQLite Audit Trail (Schema v5):** Every turn, tool call, `v2_*` event, `test_executions` record, `safety_evidence` run, and Jev-Mem graph node/edge lives in `~/.config/nehanda/ona-v2-session.db`.

## Quick Start

```bash
# Global install via npm (Node >= 22)
npm install -g @asobacloud/nehanda

# Launch v2 interactive TUI
nehanda
```

See [Getting Started](/nehanda-cli-getting-started) for Laya provisioning, `NEHANDA_BASE_URL` / `/model` setup, and your first task.

## License

AGPL-3.0. See [NOTICE](https://github.com/AsobaCloud/nehanda-cli/blob/main/NOTICE) for third-party attributions.
