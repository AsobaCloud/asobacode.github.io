---
title: "Permissions & Sandbox"
layout: default
parent: "Nehanda CLI"
nav_order: 12
---

# Permissions & OS-Primitives Sandbox

Nehanda CLI v2 enforces permissions **at the tool boundary**: the controller passes each phase only its permitted tools, and the executor verifies both phase policy and canonical workspace paths before dispatch.

---

## Path Containment (`v2/lib/execution/sandbox.mjs`)

`resolveWithinWorkspace(target, workspace)` resolves canonical paths **including symlink targets** via `fs.realpathSync`. Any path resolving outside the workspace throws `Path outside workspace: <target>`.

---

## Phase & Write-Path Policy (`v2/lib/execution/permissions.mjs`)

| Symbol | Behavior |
|---|---|
| `allowedToolsForPhase` | Returns the exact tool allowlist for the active SDLC phase |
| `canUseTool` | Verifies tool admission before dispatch |
| `isTestPath` | Structural check for test directories (`tests/`, `v2/tests/`, `services/<service>/tests/`) |
| `canWritePath` | Requires write capability; restricts `create_tests` writes to `isTestPath` and `implement` writes to `approvedPaths` from the accepted plan |

In `v2/lib/loop.mjs`, 3 consecutive disallowed-tool attempts (`disallowedToolStreak >= 3`) abort the loop with `Tool not permitted: <name>`.

---

## Bash Validation (`lib/bashguard.mjs`)

`validateBashCommand(cmd, cwd)` parses command segments and blocks dangerous device paths (`sd*`, `hd*`, `vd*`, `xvd*`, `nvme*`, `mmcblk*`, `disk*`, `rdisk*`, `mapper/`) while allowing safe pseudo-devices (`/dev/null`, `/dev/zero`, `/dev/std*`, `/dev/tty`, `/dev/fd/`, `/dev/pts/`, `/dev/console`).

When `bashguard` flags a command in the TUI, `BlockConfirmMenu` presents:
- **`[A]` Approve for Session** — Caches session approval in-memory.
- **`[S]` Run in OS Sandbox** — Runs against a disposable project snapshot using **Apple Seatbelt** (`/usr/bin/sandbox-exec` on macOS) or **Bubblewrap** (`bwrap` on Linux) with network egress blocked by default (or allowlisted via `NEHANDA_SANDBOX_ALLOWLIST` + `NEHANDA_SANDBOX_PROXY_SOCKET`).
- **`[C]` Cancel** — Aborts execution and returns a cancellation result to the model.
