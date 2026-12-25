---
title: "Diagnostics & Runbooks"
layout: default
parent: "Nehanda CLI"
nav_order: 9
---

# Diagnostics & Runbooks (System-1 & Jev-Mem)

Use this runbook to verify **Laya / Nehanda Decision v1 (`kev-0.8b`)** System-1 health, capture `stderr` diagnostics while the Ink TUI is running, and inspect SQLite state in `~/.config/nehanda/ona-v2-session.db`.

---

## 1. Laya Readiness & Daemon Contract

On startup, `ensureLayaReady()` (`lib/laya_sidecar.mjs`) enforces two hard preconditions before the TUI launches:
1. `${NEHANDA_HOME:-~/.nehanda}/.laya-ready` and `${NEHANDA_HOME:-~/.nehanda}/venv/bin/python` must exist.
2. Warm `loadLaya(60000)` must return a health payload (`_health_payload` in `lib/scripts/laya_worker.py`) whose `loaded` array names both **`english`** and **`multilingual`**, alongside `revisions` and `device` maps.

By default on macOS/Linux, Laya runs as a **shared Unix-socket daemon** at `LAYA_SOCKET` (default `os.tmpdir()/laya-<sha256(NEHANDA_HOME)[0:12]>.sock`). Set `LAYA_TRANSPORT=stdio` to force a per-process child.

If startup fails, repair provisioning with:
```bash
bash lib/scripts/ensure-laya-env.sh
```

---

## 2. Capturing `stderr` Logs

The Ink TUI occupies the alternate screen, so redirect `stderr` to a file in **Terminal 1** and inspect it from **Terminal 2**:

```bash
# Terminal 1: launch v2 TUI with stderr captured
NEHANDA_V2=1 node ./bin/nehanda-ui.mjs 2> /tmp/nehanda-stderr.log
```

### Log Tag Reference

| Tag | Emitted By | Meaning |
|---|---|---|
| `[laya-sidecar] warming Laya sidecar...` | `ensureLayaReady` | Startup warm load started |
| `[laya-sidecar] Laya ready.` | `ensureLayaReady` | Warm load succeeded; System-1 is live |
| `[laya-sidecar] Laya is not provisioned.` | `ensureLayaReady` | `.laya-ready` marker or venv Python missing |
| `[laya-sidecar] worker exited with code N` | `attachChild` | Python daemon crashed |
| `[laya-worker] loaded english checkpoint in Nms` | `laya_worker.py` | Healthy checkpoint load latency |
| `[laya] WARNING: System-1 degraded — ...` | `queryLaya` | Prediction failed; heuristics active |
| `[startup] Cannot start: Laya (System-1) is required.` | Entry points | Startup aborted due to System-1 failure |

---

## 3. Degradation vs. Fail-Loud Behavior

- **Write/Read memory plane:** `queryLaya` (`lib/laya.mjs`) returns `{ok: false, degraded: true, answers: heuristicAnswers(...)}` on timeout/failure and logs a visible `stderr` warning.
- **Dual-gate judges (`_judgeSufficiency` / `_judgeGrounding`):** In `v2/lib/controller.mjs`, if `r.degraded` is `true`, the controller records a degraded event and **fails loud** with `LayaUnavailableError` rather than advancing a phase on heuristic numbers.

---

## 4. SQLite Diagnostic Queries (`ona-v2-session.db`)

Inspect the v2 database from Terminal 2:

```bash
DB="$HOME/.config/nehanda/ona-v2-session.db"

# Current phase per conversation
sqlite3 "$DB" "SELECT id, phase, datetime(last_active, 'unixepoch') FROM conversations ORDER BY last_active DESC LIMIT 5;"

# Recent v2 events in the active task cycle
sqlite3 "$DB" "SELECT id, event_type, substr(payload_json, 1, 120) FROM events ORDER BY id DESC LIMIT 15;"

# Jev-Mem node and edge counts
sqlite3 "$DB" "SELECT (SELECT COUNT(*) FROM memories) AS nodes, (SELECT COUNT(*) FROM memory_edges) AS edges;"

# Recent test execution verdicts (JUnit-authoritative)
sqlite3 "$DB" "SELECT id, classification, exit_code, command FROM test_executions ORDER BY id DESC LIMIT 10;"
```
