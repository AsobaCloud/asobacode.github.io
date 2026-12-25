---
title: "Database & Events"
layout: default
parent: "Nehanda CLI"
nav_order: 14
---

# Database & Events (Schema v5)

Nehanda CLI v2 persists all session state, execution provenance, Jev-Mem graphs, and workflow records in a local SQLite database (`better-sqlite3`, `PRAGMA journal_mode = WAL`).

---

## Location & Settings

| Setting | Value |
|---|---|
| **v2 Default Path** | `~/.config/nehanda/ona-v2-session.db` (`NEHANDA_DIR` + `NEHANDA_V2='1'`) |
| **v1 Legacy Path** | `~/.config/nehanda/ona-session.db` (sunsetting) |
| **Schema Version** | `SCHEMA_VERSION = 5` (`schema.sql` and `v2/schema.sql` are byte-identical) |
| **Journal Mode** | `WAL` (Write-Ahead Logging) |

---

## Core Tables (Schema v5)

- **Session & Workflow:** `schema_meta`, `conversations` (`phase` defaults to `'idle'`), `sessions`, `state`, `plans`, `summaries`, `events`, `records` (added in Schema v5 for the `#66` explore-convergence contract), `settings_snapshot`, `task_ratings`.
- **Jev-Mem Graph:** `memories` (`provenance`, `entities_json`, `t_episodic`, `t_semantic`, `t_procedural`, `t_preference`, `observation_ts`), `memories_fts` (FTS5 `porter unicode61`), `memory_edges` (`semantic | temporal | causal | entity`, `UNIQUE(src_id, dst_id, relation)`), `laya_jev_state`, `pinned_context`.
- **Evidence & Audit:** `transcript_entries`, `hook_invocations`, `tool_permission_log`, `red_evidence`, `safety_evidence`, `test_executions`.

---

## v2 Event Model (`v2_*`)

V2 events are stored in `events` with a `v2_` prefix and scoped to the current task cycle (`id >= MAX(id)` where `event_type = 'v2_task'`):

- **Lifecycle & Gates:** `v2_task`, `v2_phase`, `v2_sufficiency`, `v2_grounding`, `v2_explore_complete`, `v2_diagnosis`, `v2_diagnose_packaged`, `v2_plan`, `v2_plan_approval`, `v2_reset_ack`, `v2_completion`.
- **Execution & Safety:** `v2_test_execution`, `v2_red`, `v2_green`, `v2_file_write`, `v2_implementation`, `v2_safety`, `v2_coverage_execution`, `v2_fix_confirmation`, `v2_commit_attempt`, `v2_commit_outcome`, `v2_commit_authorization`, plus `safety_checker` events recorded by `lib/safety-gate.mjs`.

---

## Test & Safety Evidence Contracts

- **`test_executions`:** Written by `lib/workflow.mjs → captureTestExecution`. The structured JUnit artifact (`lib/testEvidence.mjs`) is authoritative: if JUnit reports `failed`/`errored`, `verdictExit` is forced to `1` even if the shell pipeline exited `0`.
- **Red/Green Identity:** `getCurrentGreenEvidence` must match `red.command`, run on the same test files, and pass `isCurrentTestExecution` source/test hash checks.
- **Safety Gate:** `hasCurrentSafetyChecks` requires all three checkers (JS, Shell, Python) to have `passed === true`, `exit_code = 0`, a single shared `runId`, and matching `sourceSnapshot(cwd)`.
