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
  <p class="quick-start-subtext" style="margin-top: 0; margin-bottom: 20px;">
    An agentic terminal assistant for energy systems research and governed software engineering—with built-in verification, OS sandboxing, and a local SQLite audit trail you own.
  </p>
  <a href="{{ site.baseurl }}/nehanda-cli-getting-started" class="quick-start-button">
    Get Started →
  </a>
</div>

```bash
npm install -g @asobacloud/nehanda && nehanda
```

## Explore the Documentation

<div class="section-cards">
  <div class="section-card">
    <h3>🚀 Getting Started</h3>
    <p>Install Nehanda CLI, connect your inference provider or local model, and run your first governed session.</p>
    <a href="{{ site.baseurl }}/nehanda-cli-getting-started" class="section-link">Quickstart →</a>
  </div>

  <div class="section-card">
    <h3>🧠 Core Concepts</h3>
    <p>Understand System-1/System-2 cognition, Jev-Mem memory graphs, and the 11-phase SDLC state machine.</p>
    <a href="{{ site.baseurl }}/nehanda-cli-core-concepts" class="section-link">Read Concepts →</a>
  </div>

  <div class="section-card">
    <h3>🛠️ Guides & Workflows</h3>
    <p>Interactive TUI recovery, headless pipe mode, provider &amp; Decision v1 setup, MCP/ODSE telemetry, and hooks.</p>
    <a href="{{ site.baseurl }}/nehanda-cli-repl" class="section-link">Browse Guides →</a>
  </div>

  <div class="section-card">
    <h3>📖 Operations & Reference</h3>
    <p>Diagnostics, L0–L5 model evaluation, built-in tools, sandbox permissions, configuration, and SQLite schema.</p>
    <a href="{{ site.baseurl }}/nehanda-cli-diagnostics" class="section-link">View Reference →</a>
  </div>
</div>

## What It Does

- **Governed Engineering:** Explores your codebase read-only, requires failing tests before production edits, pauses for plan approval, and verifies branch coverage before committing.
- **OS-Level Sandboxing:** Runs untrusted shell commands inside disposable macOS Seatbelt or Linux Bubblewrap environments with default-deny network egress.
- **Energy-Native (ODS-E):** Normalizes multi-OEM solar, wind, and BESS telemetry from MCP servers into clean terminal tables.
- **Local Ownership:** Stores every conversation turn, memory graph, and test verdict locally in SQLite with no cloud persistence dependency.

## License

AGPL-3.0. See [NOTICE](https://github.com/AsobaCloud/nehanda-cli/blob/main/NOTICE) for third-party attributions.
