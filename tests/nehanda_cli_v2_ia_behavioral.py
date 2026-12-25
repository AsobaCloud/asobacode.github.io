#!/usr/bin/env python3
"""
Behavioral test for Nehanda CLI v2 Information Architecture & Docs (#3).
Verifies:
- Diataxis-aligned 5-group IA in _data/navigation.yml and dynamic rendering in _layouts/default.html
- Cmd+K / Ctrl+K search focus in _layouts/default.html
- v2.0.0 product alignment across nehanda-cli*.md and llms.txt
- New Operations & Diagnostics pages (nehanda-cli-diagnostics.md, nehanda-cli-evaluation.md)
"""

import os
import re
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(rel_path):
    path = os.path.join(REPO_ROOT, rel_path)
    assert os.path.isfile(path), f"Missing file: {rel_path}"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def test_navigation_groups():
    nav = read("_data/navigation.yml")
    expected_groups = [
        "Overview & Getting Started",
        "Core Concepts",
        "Guides & Workflows",
        "Operations & Diagnostics",
        "Reference",
    ]
    for group in expected_groups:
        assert group in nav, f"_data/navigation.yml missing group '{group}'"
    for url in [
        "/nehanda-cli-diagnostics",
        "/nehanda-cli-evaluation",
        "/nehanda-cli-getting-started",
        "/nehanda-cli-core-concepts",
        "/nehanda-cli-architecture",
        "/nehanda-cli-sdlc",
        "/nehanda-cli-repl",
        "/nehanda-cli-pipe-mode",
        "/nehanda-cli-providers",
        "/nehanda-cli-mcp",
        "/nehanda-cli-hooks",
        "/nehanda-cli-tools",
        "/nehanda-cli-permissions",
        "/nehanda-cli-configuration",
        "/nehanda-cli-database",
    ]:
        assert url in nav, f"_data/navigation.yml missing url '{url}'"


def test_layout_dynamic_nav_and_search_shortcut():
    layout = read("_layouts/default.html")
    assert "site.data.navigation" in layout, "_layouts/default.html must render sidebar from site.data.navigation"
    assert "nav-separator" in layout, "_layouts/default.html must render group separators (.nav-separator)"
    assert re.search(r"metaKey|ctrlKey", layout) and "search-input" in layout, (
        "_layouts/default.html must bind Cmd+K / Ctrl+K to #search-input"
    )


def test_overview_v2():
    overview = read("nehanda-cli.md")
    assert "2.0.0" in overview, "nehanda-cli.md must state version 2.0.0"
    assert "section-cards" in overview, "nehanda-cli.md must use section-cards for documentation signposting"
    assert "npm install -g @asobacloud/nehanda" in overview, "nehanda-cli.md must show npm install"
    assert ".mjs" not in overview, "nehanda-cli.md landing page should not expose internal .mjs module paths"


def test_getting_started_v2():
    gs = read("nehanda-cli-getting-started.md")
    assert "ona-v2-session.db" in gs, "Getting Started must reference ona-v2-session.db"
    assert "nehanda" in gs, "Getting Started must document nehanda CLI"
    for noise in ["sunsetting", "ona-code", "bin/agent.mjs"]:
        assert noise not in gs, f"Getting Started must not contain internal v1 noise '{noise}'"


def test_no_internal_v1_noise():
    for page in [
        "nehanda-cli.md",
        "nehanda-cli-getting-started.md",
        "nehanda-cli-architecture.md",
        "nehanda-cli-repl.md",
        "nehanda-cli-database.md",
        "nehanda-cli-configuration.md",
        "nehanda-cli-tools.md",
        "nehanda-cli-sdlc.md",
    ]:
        content = read(page)
        for noise in ["sunsetting", "Legacy v1", "ona-code", "lib/orchestrate.mjs", "bin/agent.mjs"]:
            assert noise not in content, f"{page} must not contain internal v1 noise '{noise}'"


def test_architecture_v2():
    arch = read("nehanda-cli-architecture.md")
    assert "v2/lib/controller.mjs" in arch, "Architecture must document v2/lib/controller.mjs"
    assert "v2/lib/loop.mjs" in arch, "Architecture must document v2/lib/loop.mjs"
    assert "v2/bin/cli.mjs" in arch, "Architecture must document v2/bin/cli.mjs"


def test_repl_and_providers_v2():
    repl = read("nehanda-cli-repl.md")
    for cmd in ["/resume", "/retry", "/commit", "/done"]:
        assert cmd in repl, f"nehanda-cli-repl.md missing v2 command '{cmd}'"
    assert "Esc" in repl, "nehanda-cli-repl.md missing Esc cancellation/recovery"

    providers = read("nehanda-cli-providers.md")
    assert "kev-0.8b" in providers, "nehanda-cli-providers.md must document kev-0.8b System-1 engine"
    assert "laya" in providers.lower(), "nehanda-cli-providers.md must document laya System-1 engine"


def test_database_and_config_v2():
    db = read("nehanda-cli-database.md")
    assert "Schema v5" in db or "SCHEMA_VERSION = 5" in db or "schema v5" in db, "nehanda-cli-database.md must document Schema v5"
    assert "ona-v2-session.db" in db, "nehanda-cli-database.md must document ona-v2-session.db"
    assert "records" in db, "nehanda-cli-database.md must document the v5 records table"
    assert "v2_task" in db or "v2_" in db, "nehanda-cli-database.md must document v2_* event types"

    cfg = read("nehanda-cli-configuration.md")
    assert "NEHANDA_DIR" in cfg, "nehanda-cli-configuration.md must document NEHANDA_DIR"
    assert "NEHANDA_BASE_URL" in cfg, "nehanda-cli-configuration.md must document NEHANDA_BASE_URL"


def test_tools_and_permissions_v2():
    tools = read("nehanda-cli-tools.md")
    assert "v2/lib/tools/index.mjs" in tools, "nehanda-cli-tools.md must reference v2/lib/tools/index.mjs"
    perms = read("nehanda-cli-permissions.md")
    assert "resolveWithinWorkspace" in perms, "nehanda-cli-permissions.md must document resolveWithinWorkspace"
    assert "v2/lib/execution/permissions.mjs" in perms, "nehanda-cli-permissions.md must reference v2/lib/execution/permissions.mjs"


def test_diagnostics_and_evaluation_pages():
    diag = read("nehanda-cli-diagnostics.md")
    assert "ensureLayaReady" in diag, "nehanda-cli-diagnostics.md must document ensureLayaReady"
    assert "[laya-sidecar]" in diag, "nehanda-cli-diagnostics.md must document stderr log tags"
    assert "ona-v2-session.db" in diag, "nehanda-cli-diagnostics.md must reference ona-v2-session.db"

    eval_doc = read("nehanda-cli-evaluation.md")
    assert "L0" in eval_doc and "L5" in eval_doc, "nehanda-cli-evaluation.md must document L0-L5 evaluation"
    assert "/tmp/ona-model-eval" in eval_doc, "nehanda-cli-evaluation.md must document /tmp/ona-model-eval fixture"


def test_llms_txt_v2():
    llms = read("llms.txt")
    assert "Schema v5" in llms, "llms.txt must reference Schema v5"
    assert "nehanda-cli-diagnostics" in llms, "llms.txt must link nehanda-cli-diagnostics"
    assert "nehanda-cli-evaluation" in llms, "llms.txt must link nehanda-cli-evaluation"


if __name__ == "__main__":
    tests = [
        test_navigation_groups,
        test_layout_dynamic_nav_and_search_shortcut,
        test_overview_v2,
        test_getting_started_v2,
        test_no_internal_v1_noise,
        test_architecture_v2,
        test_repl_and_providers_v2,
        test_database_and_config_v2,
        test_tools_and_permissions_v2,
        test_diagnostics_and_evaluation_pages,
        test_llms_txt_v2,
    ]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"PASS: {t.__name__}")
        except (AssertionError, OSError) as e:
            print(f"FAIL: {t.__name__} - {e}")
            failed += 1
    if failed:
        print(f"RED: {failed}/{len(tests)} tests failed")
        sys.exit(1)
    print("ALL TESTS PASSED")
