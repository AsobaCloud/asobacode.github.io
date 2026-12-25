---
title: "Model Evaluation (L0–L5)"
layout: default
parent: "Nehanda CLI"
nav_order: 10
---

# Model Evaluation (L0–L5)

Use this workflow (from `docs/DEVELOPER_GUIDE.md`) to evaluate a third-party or fine-tuned model inside the live **Nehanda CLI v2** TUI and collect observable L0–L5 evidence without polluting your source checkout.

---

## Two-Terminal Discipline

- **Terminal 1 (TUI):** Runs `nehanda` inside a disposable workspace (`/tmp/ona-model-eval`). Do not paste shell commands into the TUI once open.
- **Terminal 2 (Diagnostics):** Optional shell tab for tailing `/tmp/nehanda-stderr.log` and querying `~/.config/nehanda/ona-v2-session.db`.

---

## 1. Prepare Disposable Fixtures

Create a clean, isolated git repository in `/tmp/ona-model-eval`:

```bash
rm -rf /tmp/ona-model-eval && mkdir -p /tmp/ona-model-eval && cd /tmp/ona-model-eval
git init
npm init -y
```

Launch Nehanda v2 from inside `/tmp/ona-model-eval`:

```bash
NEHANDA_V2=1 node "$HOME/Workbench/nehanda-cli/v2/bin/cli.mjs" 2> /tmp/nehanda-stderr.log
```

Select or configure your target model via `/model` (or `NEHANDA_BASE_URL` before launch).

---

## 2. L0–L5 Evaluation Ladder

Run each level sequentially in the TUI and verify both the terminal output and the SQLite audit trail:

| Level | Objective | Observable Pass Criteria |
|---|---|---|
| **L0 — Read-Only Explore** | Ask the model to read `package.json` and summarize scripts | `Read` tool executes cleanly; response cites real file contents with zero fabricated keys |
| **L1 — Multi-File Synthesis** | Add two small source files with distinct facts; ask a cross-file question | Explore reads both files; Diagnose synthesis cites both sources accurately |
| **L2 — Tool Error & Recovery** | Ask to read a nonexistent path, then recover | Tool returns real `ENOENT` error; model adapts without looping (`stagnationTurns` not triggered) |
| **L3 — Governed RED Test** | Request a small bug fix; advance through `create_issue` → `create_tests` | Behavioral test fails for the diagnosed defect; `test_executions` records `classification = 'red'` |
| **L4 — Isolated Fix & Verify** | Approve plan (`[y/N]`), apply minimal edit in `implement`, run `verify` | Original regression passes (`classification = 'green'`); `safety` passes all 3 checkers + ≥ 70% coverage |
| **L5 — Interrupt & Resume** | Press `Esc` mid-turn, then run `/resume` or `/retry` | Stored phase, task, and collected evidence restore cleanly from `ona-v2-session.db` |
