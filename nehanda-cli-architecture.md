---
title: "Architecture"
layout: default
parent: "Nehanda CLI"
nav_order: 3
---

# v2 System Architecture

Nehanda CLI v2 is built around **one model, one tool loop, and a deterministic phase controller**, separating session history from Jev-Mem recall and enforcing permissions at the tool boundary.

> **v1 Sunsetting Boundary:** Legacy v1 files (`bin/agent.mjs`, `lib/orchestrate.mjs`, `lib/compact.mjs`, and the non-v2 `applyDiffBlocks` branch of `bin/nehanda-ui.mjs`) are deprecated. All active execution routes through `v2/bin/cli.mjs` (`NEHANDA_V2=1`).

## v2 Boot Chain

1. **`v2/bin/cli.mjs`** — Sets `process.env.NEHANDA_V2 = '1'` and delegates to `bin/nehanda-ui.mjs`.
2. **`bin/nehanda-ui.mjs`** (v2 branch) — Mounts the Ink TUI, resolves the workspace (`git rev-parse --show-toplevel`), creates the OpenAI-compatible provider (`createV2Provider`, default `https://nehanda-ml.asoba.co/v1`), registers sandboxed explore tools (`Read`, `Glob`, `Grep`, `NotebookRead`), and initializes `createController`.
3. **`v2/lib/controller.mjs`** — The v2 harness core. Restores task and phase state from `~/.config/nehanda/ona-v2-session.db`, manages phase transitions (`setPhase` with prerequisite and concurrency guards), runs dual-gate sufficiency/grounding judges, and coordinates verification and commits.
4. **`v2/lib/loop.mjs`** (`runAgentLoop`) — Single-model tool loop with cancellation checks (`isCancelled()`), disallowed-tool streak guards (≥ 3), empty-observation retries, and stagnation detection (≥ 2 turns without novel calls triggers a `<250`-word summary).

## Active v2 Module Map

| Layer | Active Modules | Responsibility |
|---|---|---|
| **Entry & UI Adapter** | `v2/bin/cli.mjs`, `bin/nehanda-ui.mjs`, `lib/ui.mjs` | Select v2, mount Ink TUI, forward operator input, approvals, and `Esc` cancellation |
| **Harness Core & Loop** | `v2/lib/controller.mjs`, `v2/lib/loop.mjs`, `v2/lib/context.mjs` | Phase handlers, `runAgentLoop`, diagnose-pack assembly, deterministic grounding |
| **Workflow & Gates** | `v2/lib/workflow/machine.mjs`, `lib/workflow.mjs` | 11-phase SDLC transitions, source/test snapshots, JUnit red/green evidence |
| **Tools & Sandbox** | `v2/lib/tools/index.mjs`, `lib/tools.mjs`, `v2/lib/execution/permissions.mjs`, `v2/lib/execution/sandbox.mjs`, `lib/bashguard.mjs` | Phase-scoped tool admission, `resolveWithinWorkspace` symlink containment, bash validation |
| **Verification & Safety** | `v2/lib/execution/verification.mjs`, `lib/testEvidence.mjs`, `lib/safety-gate.mjs`, `lib/branch-coverage-collector.mjs` | Regression runner, JUnit/LCOV rewriting, JS/Shell/Python safety checkers, ≥ 70% branch coverage |
| **System-1 & Jev-Mem** | `v2/lib/memory/laya.mjs`, `v2/lib/memory/jev.mjs`, `lib/laya.mjs`, `lib/laya_sidecar.mjs`, `lib/scripts/laya_worker.py`, `lib/system1.mjs`, `lib/kev.mjs`, `lib/jev_read.mjs`, `lib/jev_write.mjs` | Laya Unix-socket daemon or `kev-0.8b` HTTP predict, RRF + beam retrieval, graph ingestion |
| **Providers & Auth** | `v2/lib/providers/openai.mjs`, `lib/openaiCompat.mjs`, `lib/modelConfig.mjs`, `lib/auth.mjs` | OpenAI-compatible chat completions, token budgeting (`32768` ctx / `4096` max), credential isolation |
| **Persistence & GitHub** | `lib/store.mjs`, `v2/schema.sql`, `lib/transcript.mjs`, `v2/lib/github.mjs` | SQLite WAL store (`ona-v2-session.db`, Schema v5), `v2_*` events, Project #4 issue & commit helpers |

## Turn Lifecycle (`runAgentLoop`)

1. **Task Start & Restoration:** `beginTask` records a `v2_task` event; on resume, `controller.mjs` restores the persisted phase and prior evidence from SQLite.
2. **Context & Jev-Mem Retrieval:** `jev_read.mjs` runs RRF anchoring (`k=60`) and budgeted beam search (`BEAM_W=4`, `MAX_DEPTH=3`, `TOP_K_EVIDENCE=6`) to supply labeled recall while keeping session history and Jev-Mem separate.
3. **Model & Tool Loop:** `v2/lib/providers/openai.mjs` invokes the endpoint with phase-admitted tools. Tool results are written to Jev-Mem (`ingestObservation`) and returned verbatim to the model (failures are returned as tool errors, not fatal crashes).
4. **Dual-Gate Evaluation:** `_judgeSufficiency` (`laya.assessEvidence` + deterministic floor) and `_judgeGrounding` (`laya.judgeGrounding` + `deterministicGrounding`) gate progression. If System-1 is degraded during a dual-gate check, the controller fails loud with `LayaUnavailableError`.
5. **Checkpointing & Cancellation:** Every phase output and side-effect attempt (e.g., GitHub issue creation) is checkpointed before advancing so `Esc` or transport failures can be resumed cleanly.

## Cross-Cutting Concerns

- [Core Concepts](/nehanda-cli-core-concepts) — System-1/System-2 theory and Jev-Mem context economics
- [SDLC Workflow](/nehanda-cli-sdlc) — 11-phase state machine and evidence contracts
- [Permissions & Sandbox](/nehanda-cli-permissions) — Tool admission and OS-primitives confinement
- [Database & Events](/nehanda-cli-database) — Schema v5 tables and `v2_*` event model
