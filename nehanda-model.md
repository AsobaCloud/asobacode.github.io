---
title: "Nehanda Models"
layout: default
---

<div class="page-header">
  <h1>Nehanda Open-Weight Models</h1>
  <div class="version-badge">
    <span class="version-label">Latest</span>
    <span class="version-value">v4.3 Base / v4.2 Research / Decision v1</span>
    <span class="version-separator">|</span>
    <span class="version-label">License</span>
    <span class="version-value">Open Weight</span>
  </div>
</div>

<div class="quick-start-section">
  <a href="https://huggingface.co/asoba/nehanda-v4.3-27B" class="quick-start-button" target="_blank">
    v4.3 Base (HuggingFace)
  </a>
  <a href="https://huggingface.co/asoba/nehanda-v4.3-GGUF" class="quick-start-button" style="margin-top: 12px; display: inline-block; font-size: 0.95em;" target="_blank">
    v4.3 Quantized GGUF
  </a>
  <a href="https://huggingface.co/asoba/nehanda-v4.2-27B-research" class="quick-start-button" style="margin-top: 12px; display: inline-block; font-size: 0.95em;" target="_blank">
    v4.2 Research (32K)
  </a>
  <a href="https://huggingface.co/asoba/nehanda-decision-v1" class="quick-start-button" style="margin-top: 12px; display: inline-block; font-size: 0.95em;" target="_blank">
    Decision v1 (0.8B)
  </a>
  <p class="quick-start-subtext">
    Open-weight epistemic models built for <strong>research sovereignty</strong>: operator-controlled engagement, strict source-boundary fidelity, and local deployment on commodity GPUs.
    <br><br>
    Read the full technical report: <a href="https://asoba.co/nehanda-v4-report" target="_blank">Research Sovereignty and Agentic Deep Research: Nehanda v4.3</a>
  </p>
</div>

## Overview

**Nehanda v4** is a library of 27B open-weight models produced by one training pipeline on an abliterated **Qwen3.8-27B** base (`huihui-ai/Huihui-Qwen3.8-27B-abliterated`), complemented by **Nehanda Decision v1** (`asoba/nehanda-decision-v1`), a 0.8B System-1 decision model used in [Nehanda CLI](/nehanda-cli).

- **Research Sovereignty:** Adapting an abliterated base removes upstream vendor refusal boundaries so the operator—not the model vendor—decides what primary sources are examined, while the epistemic curriculum enforces evidence-first, uncertainty-aware answers.
- **Architectural Continuity (`qwen3_5`):** Both Qwen3.6-27B (v3.1) and Qwen3.8-27B (v4) share the 64-layer `qwen3_5` hybrid architecture interleaving **Gated DeltaNet** (linear attention with fixed-size recurrent state) and **Gated Attention** in a 3:1 ratio. Constant-size recurrent state keeps memory and compute bounded at **32,768+ tokens**, making `q4_k_m` local inference (~17 GB weights) viable on a single 24 GB GPU. Vision towers are stripped at load (`finetune_vision=False`).

---

## Model Portfolio

### Nehanda v4.3 Base (`asoba/nehanda-v4.3-27B`) {#nehanda-v43-base}

**Nehanda v4.3 Base** is the latest retrained Base checkpoint—built specifically to correct `<think>` supervision and formatting issues from the older Qwen3.6 JSONL training set—for answering from authoritative documents the operator already holds.

- **FACTS Grounding Score:** **87.21%** (750/860 majority vote on the standardized 3-judge panel: `gemini-3.5-flash-lite`, `gpt-4o-mini`, `claude-sonnet-5`), ranking **#1** on the public FACTS Grounding leaderboard ahead of GPT-6.1 Terra (84.2%), GPT-6 Sol (83.3%), Gemini 4 Neon (81.6%), Gemma 4 26B A4B (77.8%), and Claude Sonnet 5.6 (73.0%).
- **Primary Use Cases:** Single-turn RAG synthesis, O&M triage (e.g., PV Insight over 20,695 indexed OEM manual chunks), incident dossiers, and compliance/diligence analysis without `<think>` token overhead.
- **Artifacts:** Merged 16-bit weights (`asoba/nehanda-v4.3-27B`) and quantized GGUF (`asoba/nehanda-v4.3-GGUF`).

### Nehanda v4.2 Research (`asoba/nehanda-v4.2-27B-research`) {#nehanda-v42-research}

**Nehanda v4.2 Research** is an earlier rank-64 LoRA specialization fine-tuned on top of the older v4.2 Base over **32,768-token** OpenResearcher trajectories for open-ended, multi-turn evidence discovery.

- **FACTS Grounding Score:** **70.35%** (605/860 majority vote; 30/860 items hit the 1,024-token generation limit inside `<think>` tags on single-turn FACTS prompts, whereas v4.3 Base removed `<think>` supervision).
- **Capabilities:** Multi-turn `browser_search`, `browser_open`, and `browser_find` orchestration with explicit `[n]`-cursor state, interleaved `<think>` hypothesis revision, and 25% grounding SFT replay.
- **Primary Use Cases:** Open-ended market, macro, and regulatory diligence (e.g., Zorora briefs) where the model must actively locate, navigate, and reconcile external sources across a 32K loop.

### Nehanda Decision v1 (`asoba/nehanda-decision-v1`) {#nehanda-decision-v1}

**Nehanda Decision v1** is Asoba's open-weight **0.8B System-1 decision model** used by [Nehanda CLI v2](/nehanda-cli) (configured via `kev-0.8b` in `lib/system1.mjs`) as a fast, HTTP-served (`POST /v1/systemone`) System-1 control plane alongside Laya for memory routing, evidence sufficiency, and grounding gates.

---

## Key Results (FACTS Grounding Benchmark)

Evaluated on the 860-example public split (`google/FACTS-grounding-public`) under the standardized 3-judge majority-vote protocol (`gemini-3.5-flash-lite`, `gpt-4o-mini`, `claude-sonnet-5`).

<img src="{{ site.baseurl }}/assets/images/facts_grounding_leaderboard.svg" alt="FACTS Grounding Leaderboard" class="screenshot">

<div class="results-table-container">
<table class="results-table">
<thead>
<tr>
<th>Model</th>
<th>FACTS Grounding Score</th>
<th>Parameters</th>
<th>Access / Notes</th>
</tr>
</thead>
<tbody>
<tr class="nehanda-row">
<td><strong>Nehanda v4.3 Base</strong></td>
<td class="score-highlight">87.21%</td>
<td>27B (dense)</td>
<td>Self-hosted (750/860 majority vote; <code>run-003</code>)</td>
</tr>
<tr>
<td>GPT-6.1 Terra</td>
<td>84.2% (±1.7%)</td>
<td>Undisclosed</td>
<td>Proprietary (OpenAI)</td>
</tr>
<tr>
<td>GPT-6 Sol</td>
<td>83.3% (±1.8%)</td>
<td>Undisclosed</td>
<td>Proprietary (OpenAI)</td>
</tr>
<tr class="nehanda-row">
<td><strong>Nehanda v3.1</strong></td>
<td class="score-highlight">82.21%</td>
<td>27B (dense)</td>
<td>Self-hosted (707/859; Qwen3.6-27B baseline)</td>
</tr>
<tr>
<td>Gemini 4 Neon</td>
<td>81.6% (±1.8%)</td>
<td>Undisclosed</td>
<td>Proprietary (Google)</td>
</tr>
<tr>
<td>Gemini Helium</td>
<td>80.9% (±1.9%)</td>
<td>Undisclosed</td>
<td>Proprietary (Google)</td>
</tr>
<tr>
<td>GPT-6 Astra</td>
<td>80.1% (±1.9%)</td>
<td>Undisclosed</td>
<td>Proprietary (OpenAI)</td>
</tr>
<tr>
<td>Gemini 4 Hydrogen</td>
<td>78.7% (±1.9%)</td>
<td>Undisclosed</td>
<td>Proprietary (Google)</td>
</tr>
<tr>
<td>Gemma 4 26B A4B</td>
<td>77.8% (±2.0%)</td>
<td>25.2B total (3.8B active MoE)</td>
<td>Open-weight (Google)</td>
</tr>
<tr>
<td>Gemma 4 31B</td>
<td>75.8% (±2.0%)</td>
<td>30.7B (dense)</td>
<td>Open-weight (Google)</td>
</tr>
<tr>
<td>Qwen 3.8 Max</td>
<td>73.8% (±2.1%)</td>
<td>2.4T total (95B active MoE)</td>
<td>Open-weight / API (Alibaba)</td>
</tr>
<tr>
<td>Claude Sonnet 5.6</td>
<td>73.0% (±2.1%)</td>
<td>Undisclosed</td>
<td>Proprietary (Anthropic)</td>
</tr>
<tr class="nehanda-row">
<td><strong>Nehanda v4.2 Research</strong></td>
<td>70.35%</td>
<td>27B (dense)</td>
<td>Self-hosted (605/860; 32K browser-tool model, <code>run-002</code>)</td>
</tr>
<tr>
<td>Grok 4.7</td>
<td>68.6% (±2.2%)</td>
<td>Undisclosed (~2.1T reported)</td>
<td>Proprietary (xAI)</td>
</tr>
<tr>
<td>Claude Opus 5.5</td>
<td>62.4% (±2.3%)</td>
<td>Undisclosed</td>
<td>Proprietary (Anthropic)</td>
</tr>
</tbody>
</table>
</div>

> **Nehanda v4.3 Base (87.21%)** ranks #1 on the 860-example FACTS Grounding public benchmark—**+9.41 percentage points** ahead of Gemma 4 26B A4B (77.8%), **+11.41 percentage points** ahead of Gemma 4 31B (75.8%), and **+13.41 percentage points** ahead of Qwen 3.8 Max (2.4T / 95B active, 73.8%)—on weights an operator can self-host on a single 24 GB GPU.

---

## Training Pipeline (Nehanda v4)

One shared **rank-64 QLoRA** (`r = 64`, `α = 128`, `paged_adamw_8bit`, `bf16`, Unsloth 4-bit) pipeline on `huihui-ai/Huihui-Qwen3.8-27B-abliterated` produces the v4 models. Stages 1–5 produced `asoba/nehanda-v4.2-27b`, and Stage 6 trained on top of `v4.2-27b` to produce `asoba/nehanda-v4.2-27B-research`. `asoba/nehanda-v4.3-27B` is the newer retrained Base (removing `<think>` supervision issues from the older Qwen3.6 JSONL set):

| Stage | Format | Learning Rate | Context | Key Details |
|---|---|---|---|---|
| 1. Epistemic Foundation (SFT) | Format L | `2e-4` | 2,048 | Packed, 1 epoch; blocking gate (`≥ 0.70`) |
| 2. Epistemic Hardening (SFT) | Format L | `8e-5` | 2,048 | Packed, 1 epoch; false-premise & ranked-source RAG |
| 3. RAG Synthesis (SFT) | Format L | `2e-5` | 4,096 | Response-masked, 2 epochs; inline citations & conflict preservation |
| 4. Constitutional SFT | Format L | `2e-5` | 4,096 | Response-masked, 2 epochs; **30% replay** from Stages 2–3 |
| 5. Constitutional DPO | Format L | `2.7e-7` | 2,048 / 1,024 | `β = 0.1`, ≤ 600 steps with `DPOEarlyStopCallback` → `nehanda-v4.2-27b` / `v4.3-27B` |
| 6. Research Tool-Use SFT | Format N | `2e-5` | **32,768** | Assistant-target masked, **25% replay** on `v4.2-27b` → `nehanda-v4.2-27B-research` |

- **Format L (Grounding):** Plain text (`{PROMPT_STAGE_n}\n\n### Task:\n{input}\n\n### Response:\n{output}{EOS}`).
- **Format N (Research):** Native Qwen chat template with `browser_search`, `browser_open`, and `browser_find` schemas and preserved `<think>` reasoning.

---

## Model Variants

| Repository | Role | Format |
|---|---|---|
| `asoba/nehanda-v4.3-27B` | Single-turn RAG & grounded synthesis (87.21% FACTS) | Merged 16-bit weights |
| `asoba/nehanda-v4.3-GGUF` | Local quantized inference (`q4_k_m`, ~17 GB) | GGUF |
| `asoba/nehanda-v4.2-27B-research` | 32K multi-turn browser search & synthesis | Merged 16-bit weights |
| `asoba/nehanda-decision-v1` | 0.8B System-1 decision model for `nehanda-cli` | Open weights |
| `asoba/nehanda-v3.1-27b` | Qwen3.6-27B baseline (82.21% FACTS) | Merged 16-bit weights |
| `asoba/nehanda-v3-27b` | Earlier Qwen3.6-27B v3 release | Merged 16-bit weights |

## Citation

```
Samudzi, S. (2026). Nehanda v4 Technical Report: Research Sovereignty, Epistemic
Fine-Tuning, and Agentic Deep Research in Open-Weight 27B Models. Asoba Corporation.
Models: asoba/nehanda-v4.3-27B, asoba/nehanda-v4.2-27B-research, asoba/nehanda-decision-v1.
```

<style>
.results-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  margin: 1.5em 0;
  border: 1px solid var(--border-grey, #E0E0E0);
  border-radius: 8px;
  overflow: hidden;
  font-family: 'DM Sans', system-ui, sans-serif;
}
.results-table th {
  background: var(--neutral-grey, #F4F4F4);
  font-family: 'DM Mono', monospace;
  font-size: 0.72rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: #4a4a4a;
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid var(--border-grey, #E0E0E0);
}
.results-table td {
  padding: 12px 16px;
  font-size: 0.95rem;
  border-bottom: 1px solid var(--border-grey, #E0E0E0);
  color: var(--ink, #1a1a1a);
}
.results-table tr:last-child td { border-bottom: none; }
.results-table .score-highlight { font-weight: 700; color: var(--accent-blue, #455BF1); }
.results-table .nehanda-row { background: rgba(69, 91, 241, .08); }
blockquote {
  border-left: 3px solid var(--accent-blue, #455BF1);
  margin: 1.5em 0;
  padding: 0.8em 1.5em;
  background: rgba(69, 91, 241, .04);
  border-radius: 0 8px 8px 0;
  font-family: 'DM Sans', system-ui, sans-serif;
}
</style>
