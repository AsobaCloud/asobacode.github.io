#!/usr/bin/env python3
"""
Behavioral test for Nehanda v4 Model documentation (#4).
Verifies:
- nehanda-model.md documents Nehanda v4.3 Base (87.21%), v4.2 Research (70.35%), and v3.1 (82.21%)
- Base model Qwen3.8-27B abliterated + qwen3_5 hybrid architecture + rank-64 QLoRA
- Training pipeline (5-stage grounding + 32,768-token research specialization + replay)
- HuggingFace repos (asoba/nehanda-v4.3-27B, asoba/nehanda-v4.3-GGUF, asoba/nehanda-v4.2-27B-research)
- Leaderboard SVG asset exists and is referenced
- index.md and llms.txt reflect Nehanda v4
"""

import os
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(rel_path):
    path = os.path.join(REPO_ROOT, rel_path)
    assert os.path.isfile(path), f"Missing file: {rel_path}"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def test_nehanda_model_v4_variants_and_scores():
    doc = read("nehanda-model.md")
    assert "v4.3" in doc, "nehanda-model.md must document Nehanda v4.3 Base"
    assert "87.21%" in doc, "nehanda-model.md must include 87.21% FACTS Grounding score for v4.3 Base"
    assert "v4.2" in doc and "70.35%" in doc, "nehanda-model.md must document v4.2 Research (70.35%)"
    assert "82.21%" in doc, "nehanda-model.md must retain v3.1 baseline (82.21%)"
    for repo in [
        "asoba/nehanda-v4.3-27B",
        "asoba/nehanda-v4.3-GGUF",
        "asoba/nehanda-v4.2-27B-research",
        "asoba/nehanda-v3.1-27b",
        "asoba/nehanda-decision-v1",
    ]:
        assert repo in doc, f"nehanda-model.md missing HuggingFace repo '{repo}'"

    assert "https://asoba.co/nehanda-v4-report" in doc, "nehanda-model.md must link https://asoba.co/nehanda-v4-report"
    assert "nehanda-v4.2-27b" in doc, "nehanda-model.md must clarify v4.2-27b -> v4.2-27B-research lineage"
    for entry in ["GPT-6.1 Terra", "84.2%", "Gemini 4 Neon", "81.6%", "Gemma 4 26B A4B", "77.8%", "Claude Sonnet 5.6", "73.0%"]:
        assert entry in doc, f"nehanda-model.md missing accurate leaderboard entry '{entry}'"
    assert "Gemini 2.5 Pro Preview" not in doc, "nehanda-model.md must not contain stale Gemini 2.5 Pro Preview row"

    nav = read("_data/navigation.yml")
    assert "nehanda-decision-v1" in nav, "_data/navigation.yml must link #nehanda-decision-v1"

    providers = read("nehanda-cli-providers.md")
    assert "nehanda-decision-v1" in providers, "nehanda-cli-providers.md must reference asoba/nehanda-decision-v1"


def test_nehanda_model_architecture_and_pipeline():
    doc = read("nehanda-model.md")
    assert "Qwen3.8-27B" in doc, "nehanda-model.md must document Qwen3.8-27B"
    assert "Huihui-Qwen3.8-27B-abliterated" in doc, "nehanda-model.md must document abliterated base checkpoint"
    assert "qwen3_5" in doc and "Gated DeltaNet" in doc, "nehanda-model.md must explain qwen3_5 hybrid architecture"
    assert "32,768" in doc, "nehanda-model.md must document 32,768-token research context"
    assert "browser_search" in doc, "nehanda-model.md must document browser tools for Research model"


def test_leaderboard_svg_asset():
    svg_path = os.path.join(REPO_ROOT, "assets", "images", "facts_grounding_leaderboard.svg")
    assert os.path.isfile(svg_path), "Missing assets/images/facts_grounding_leaderboard.svg"
    doc = read("nehanda-model.md")
    assert "facts_grounding_leaderboard.svg" in doc, "nehanda-model.md must embed facts_grounding_leaderboard.svg"


def test_index_and_llms_txt():
    idx = read("index.md")
    assert "Nehanda v4" in idx and "87.21%" in idx, "index.md must reflect Nehanda v4 and 87.21% FACTS Grounding"
    llms = read("llms.txt")
    assert "Nehanda v4" in llms and "87.21%" in llms, "llms.txt must reflect Nehanda v4 and 87.21% FACTS Grounding"


if __name__ == "__main__":
    tests = [
        test_nehanda_model_v4_variants_and_scores,
        test_nehanda_model_architecture_and_pipeline,
        test_leaderboard_svg_asset,
        test_index_and_llms_txt,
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
