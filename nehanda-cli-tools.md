---
title: "Built-in Tools"
layout: default
parent: "Nehanda CLI"
nav_order: 11
---

# Built-in Tools & Safety Checkers

Nehanda CLI v2 registers tools through `v2/lib/tools/index.mjs` and `lib/tools.mjs`, enforcing phase-scoped tool admission (`v2/lib/workflow/machine.mjs`) and symlink-canonical workspace containment (`resolveWithinWorkspace`).

---

## Tool Calling Model (Native + Legacy Rescue)

- **v2 Primary Path:** `v2/lib/providers/openai.mjs` passes phase-admitted tool schemas natively to OpenAI-compatible `/chat/completions` endpoints. Failed tool executions are returned to the model as structured error results rather than crashing the loop.
- **Legacy `[TOOL_CALL]` Rescue:** For older v1 proxy deployments that strip `tools` arrays, `lib/orchestrate.mjs` supported prompt-injected `[TOOL_CALL]` parsing.

---

## Active v2 Tool Surface

### Explore & Workspace Tools (`v2/lib/tools/index.mjs`, `lib/tools.mjs`)
- **`Read`** — Reads workspace files (default line limit `200` in the v2 UI adapter), wrapped with `resolveWithinWorkspace`.
- **`Glob`** — Discovers matching files in the workspace.
- **`Grep`** — Searches file contents in the workspace.
- **`NotebookRead` / `NotebookEdit` / `NotebookExecute`** — Reads, edits (`insert`, `replace`, `delete`, `move`), and executes Jupyter notebooks via `v2/lib/notebook.mjs` and `v2/lib/scripts/notebook_kernel.py`.
- **`Write` / `Edit`** — Mutates files only in authorized phases (`create_tests` for test paths; `implement` for plan-approved paths).
- **`Bash`** — Runs commands validated by `lib/bashguard.mjs` (`validateBashCommand`) and `lib/testEvidence.mjs` (`prepareTestEvidenceCommand`).

### Safety Checkers & Coverage (`lib/safety-gate.mjs`, `lib/branch-coverage-collector.mjs`)
During the `safety` phase, `runSafetyChecks` executes all three mandated checkers under a single shared `runId` (timeout `180000 ms`, `maxBuffer` `10 MB`):
1. `node lib/scripts/js-safety-checker.cjs .`
2. `bash lib/scripts/shell-safety-checker.sh .`
3. `python3 lib/scripts/python-safety-checker.py .`

`collectBranchCoverage` (`lib/branch-coverage-collector.mjs`) binds `coverage/branch-coverage.lcov` to the current GREEN execution identity and requires `MIN_BRANCH_COVERAGE = 70` (≥ 70% changed-production branch coverage).

See [SDLC Workflow](/nehanda-cli-sdlc) for the phase-by-phase tool admission matrix.
