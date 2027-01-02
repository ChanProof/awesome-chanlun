# Neutral Open-Source ChanLun L1–L6 Semantics & Non-Repainting Benchmark Handbook

[中文版手册 (中立开源缠论L1_L6口径与防重绘对照手册_ZH.md)](./中立开源缠论L1_L6口径与防重绘对照手册_ZH.md) · [Back to `README.md`](../README.md) · [中文 README](../README.zh-CN.md)

> **Neutrality & Governance Charter**
> - **Pure academic & software-engineering comparison:** This handbook catalogues *implementation convention categories* and *reproducible self-tests* across open-source ChanLun (缠论 / Chan Theory) libraries and charting terminals. It makes **zero unverified defect allegations**, publishes **zero fabricated third-party benchmark scores**, and respects the engineering trade-offs of every community project.
> - **Scope:** Sealed **L1–L6 structural geometry** and **causal non-repainting verification** only. Higher-level signal generation beyond L6 is intentionally out of scope.
> - **Governance:** `LIVE_TRADING_APPROVED = NO` · `real_capital_trades = 0`. Educational and engineering reference only — **not financial advice (NFA)**. Prepared with **AI-assisted** editing and verified against public repository contracts.

---

## Why Two Honest Implementations Draw Different Charts

When researchers compare outputs across desktop terminals (such as Tongdaxin plugins or TradingView Pine Script indicators) and open-source Python or Rust engines (such as [`waditu/czsc`](https://github.com/waditu/czsc), [`Vespa314/chan.py`](https://github.com/Vespa314/chan.py), [`yijixiuxin/chanlun-pro`](https://github.com/yijixiuxin/chanlun-pro), [`YuYuKunKun/chanlun.py`](https://github.com/YuYuKunKun/chanlun.py), or [`liverpooler001/chanlun-02`](https://github.com/liverpooler001/chanlun-02)), disagreements rarely indicate carelessness. In practice, divergent lines come from two distinct sources:

1. **Deliberate specification choices** where the public *108 Lessons* (`《缠中说禅 108 课》`) leave an edge case open or where communities deliberately adopt a faster or more relaxed variant (for example, relaxed new strokes versus strict old strokes).
2. **Causal state-machine choices** regarding whether an intermediate structure is emitted as a provisional *candidate* or locked as an immutable *sealed* record after right-side confirmation closes.

This handbook separates **what the original text defines**, **where open-source conventions legitimately diverge**, and **how any engineer can self-test their own implementation** using [`chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes) and [`chanlun-bench`](https://github.com/ChanProof/chanlun-bench) (`v0.2.1`).

---

## Official Sealed L1–L6 Layer Reference

To avoid layer-numbering confusion during cross-repo reviews, this handbook adopts the fixed six-layer taxonomy maintained by [`ChanProof`](https://github.com/ChanProof):

| Layer | Official Sealed Scope | Primary Public Lesson Anchors | Core Engineering Question |
| :---: | :--- | :--- | :--- |
| **L1** | **Inclusion & Fractals** (包含与分型) | Lessons 62, 65 | Merge polarity order, initial tie-breaking, and right-bar close lock (`birth_k`). |
| **L2** | **Strokes / Bi** (成笔) | Lessons 62, 65, 77 | Strict old stroke (`>= 1` independent transition merged bar; `>= 5` extreme span; `3+1+3 >= 7` full members) vs. relaxed new stroke. |
| **L3** | **Line Segments & Feature Sequence** (线段与特征序列) | Lessons 67, 71, 79 | Feature-sequence inclusion, Case 1 (no gap) vs. Case 2 (gap requiring reverse fractal lock). |
| **L4** | **Central Pivot / Zhongshu** (中枢) | Lessons 18, 20 | `[ZD = max(lows), ZG = min(highs)]` with `ZD <= ZG` over three consecutive endpoint-connected sub-level legs. |
| **L5** | **Trend Types & Same-Level Decomposition** (走势类型与同级别分解) | Lessons 17, 20, 29, 63, 64 | Consolidation (one pivot) vs. trend (two or more disjoint pivots) and recursive level composition. |
| **L6** | **Objective MACD Momentum Comparison** (MACD 客观动能对比) | Lessons 24, 25, 29 | Deterministic EMA parameters, histogram area sum vs. peak height, and closed-segment alignment (objective metric only). |

---

## Five Major Engineering Convention Divergence Axes (Neutral Taxonomy)

Each axis below documents **convention categories** (never attributed as accusations against any named project) alongside the exact **reproducible self-check** to classify your own codebase or terminal script.

### 1. L1 — K-Bar Inclusion Order, Polarity Initialization & Fractal Equality

| Divergence Sub-Axis | Convention Category A | Convention Category B | Downstream Chart Impact | Self-Check Fixture Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Scan direction** | Strict chronological left-to-right streaming merge (Lesson 65). | Fixed-size sliding-window recomputation or backward scan from latest bar. | Because inclusion merging is **non-associative**, dropping early history can flip polarity and change merged bar counts across the window boundary. | `CLB-001`–`CLB-005` (`kline_inclusion`) + truncated window shift test. |
| **Initial direction seed** | First strictly non-inclusive rising or falling pair sets initial trend polarity. | Default upward assumption on bar index `0 -> 1` before strict separation appears. | Alters the very first merged chain when opening bars start flat or inside each other. | Synthetic flat-open prefix sequence with equal high/low pairs. |
| **Equal-high / equal-low fractal boundary** | Strict inequality (`>` and `<`) rejecting ties on adjacent merged bars. | Relaxed equality (`>=` or `<=`) after merging adjacent equal bars. | Affects how aggressively candidate top/bottom fractals spawn in low-volatility ranges. | `CLB-006`–`CLB-010` (`fractal_boundary`). |
| **Emission timestamp** | Dual timestamps: geometric `extreme_k` stored separately from causal lock `confirm_k` (right merged bar close, `extreme_k < confirm_k`, emitted at `birth_k = confirm_k <= k`). | Single timestamp stamped at `extreme_k` while confirmation actually arrives later. | Single-timestamp logs look predictive on charts but backdate records ahead of confirmation (`record_ts < confirm_ts`), causing `birth_k > k` future-index leaks under `bars[:k+1]` replay or `backfilled` rows in `audit-csv` (and reversed `confirm_ts < ts` rows directly trigger `causal_order_violation`). | `chanlun-bench audit-csv` dual-snapshot check. |

### 2. L2 — Strict Old Stroke (`老笔/严格笔`), New Stroke (`新笔`) & Intra-Stroke Break (`笔破坏`)

| Divergence Sub-Axis | Convention Category A (Strict Old Stroke) | Convention Category B (Relaxed New Stroke / Variants) | Trade-Off & Neutral Context | Self-Check Fixture Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Minimum merged-bar spacing** | Lesson 62/77 strict old stroke: **`>= 1` independent transition merged bar** between top and bottom fractals — equivalently **`>= 5` merged-bar span extreme-to-extreme** and **`>= 7` full-member merged bars (`3 + 1 + 3`)**. | Relaxed 4-merged-bar new stroke: no independent transition merged bar required (sometimes supplemented by raw-bar count filters). | Strict old stroke prioritizes original-text alignment and noise suppression; relaxed new stroke captures faster turns in short swings. Both are valid *if explicitly declared*. | `CLB-011`–`CLB-015` (`stroke_bar_count`). |
| **Shared-bar prohibition** | Strict non-sharing: the top fractal's three merged bars and bottom fractal's three merged bars share zero members. | Relaxed overlap or extreme-only spacing ignoring wing bar overlap. | Directly changes whether sharp V-reversals resolve as one stroke or stay pending. | V-reversal and tight-turn edge cases (`CLB-006`–`CLB-015`). |
| **Intra-stroke break (`笔破坏`) & extreme extension** | Pending candidate stroke extends on higher high / lower low while keeping previously sealed strokes immutable. | Mutable last-stroke object rewritten in place whenever a newer extreme arrives before segment lock. | Mutating a *candidate* stroke is expected; deleting or rewriting an already *confirmed* stroke record triggers `disappeared_signal_rate > 0`. | `bars[:k+1]` replay checking `candidate` vs. `sealed` separation. |

### 3. L3 — Feature-Sequence Gaps (`特征序列缺口`) & Segment Termination States

| Divergence Sub-Axis | Convention Category A (Two-Case Canon Model) | Convention Category B (Single-Case / Simplified Model) | Downstream Chart Impact | Self-Check Fixture Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Feature-sequence inclusion merge** | Apply left-to-right inclusion merging *specifically to the directional feature sequence* (`S_1, S_2, ...`) before testing fractals (Lesson 67/71). | Skip inclusion merging on feature sequence elements or reuse raw K-bar inclusion state directly. | Produces different segment breakpoints during overlapping pullbacks. | `CLB-021`–`CLB-025` (`feature_sequence`). |
| **Case 1 (no gap) vs. Case 2 (gap)** | No gap: immediate termination once forward feature fractal locks. Gap between element 1 and element 2: remain in *pending watch* until reverse feature sequence confirms a fractal. | Treat any single-stroke break of the prior swing extreme as immediate segment termination regardless of feature-sequence gap. | Simplified rules react faster visually but often reverse ("redraw") during sharp counter-trend rallies. | `CLB-026`–`CLB-030` (`segment_destruction`). |
| **Observation vs. sealed output** | Separate `pending_break_watch` from `sealed_segment_end`; only the sealed ledger feeds L4 pivot locks. | Emit a single live segment line whose endpoint relocates upon breakout cancellation. | Visually clean charts can mask mid-move retractions unless pending legs are visually dashed or logged separately. | Dual-snapshot CSV comparison across a gap-and-reclaim fixture. |

### 4. L4 / L5 — Pivot (`中枢`) Merging, Level Recursion & Same-Level Decomposition

| Divergence Sub-Axis | Convention Category A (Strict Connected Core) | Convention Category B (Merged / Rolling Box Variants) | Downstream Chart Impact | Self-Check Fixture Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Core interval vs. outer envelope** | Exact Lesson 18/20 core **`[ZD = max(lows), ZG = min(highs)]`** (`ZD <= ZG`) computed strictly from three **consecutive, endpoint-connected** sub-level legs (for example: `[100, 110]`, `[102, 110]`, `[102, 112]` yielding `[ZD=102, ZG=110]`). | Expanding/sliding bounding box tracking full oscillation envelope `[DD = min(lows), GG = max(highs)]` or recomputing overlap over the latest *N* strokes. | Rolling boxes drift continuously as new bars arrive; locked core `[ZD, ZG]` stays immutable once the third leg seals. | `CLB-031`–`CLB-035` (`pivot_extension_expansion`). |
| **Extension, 9-leg upgrade & expansion** | Explicitly separate extension (price returns inside `[ZD, ZG]`), 9-segment level upgrade, expansion (disjoint outer envelopes `[DD, GG]` touch), and rebirth (completely disjoint cores). | Merge adjacent pivots heuristically whenever outer wicks touch or within a fixed bar-distance tolerance. | Changes trend-vs.-consolidation counts (`L5`: 1 pivot vs. `>= 2` disjoint pivots). | Multi-pivot expansion fixtures (`CLB-031`–`CLB-035`). |
| **Recursion vs. fixed-period approximation** | Structural recursion `f_1 -> f_2 -> f_3` (Lessons 63–64) or explicit same-level decomposition (`同级别分解`) resetting on completed units. | Fixed chart-timeframe mapping (for example, treating 5m strokes as 30m segments without strict structural linkage). | Fixed-ratio approximations are simpler to display alongside broker charts, while strict recursion preserves level closure across markets. | Cross-timeframe timestamp alignment check (`close_ts` boundary). |

### 5. L6 — Objective MACD Momentum Comparison

> *Scope reminder:* L6 in this handbook measures **objective mathematical quantities** only — zero automated trade signals, zero price targets, and zero return claims.

| Divergence Sub-Axis | Convention Category A | Convention Category B | Impact on Reproducibility |
| :--- | :--- | :--- | :--- |
| **EMA warmup & seed** | Standard `EMA(12, 26, 9)` seeded on a fixed, recorded warmup window (with explicit `warmup_bars` metadata). | Truncated per-query slice recalculating EMA from the start of a shifting lookback window. | Changing the slice start date alters early DIF/DEA values and flip points near the zero axis. |
| **Momentum metric choice** | Contiguous histogram area sum (absolute integral) over a complete sealed leg. | Single-bar maximum histogram peak height within the leg. | A tall narrow spike and a broad shallow wave rank oppositely under peak vs. area definitions. |
| **Leg truncation timing** | Compare only completed, sealed same-level legs after causal lock (or clearly mark the current leg as `in_progress`). | Compare an incomplete halfway bar sum against an earlier completed full leg without flagging duration asymmetry. | Halfway area comparisons naturally understate ongoing momentum until the leg seals. |
| **Zero-axis reference** | Explicit numerical rule for DIF/DEA pullback toward zero (tolerance recorded in config). | Visual eyeball judgment of "close to the zero line." | Visual subjectivity prevents deterministic cross-engine reproduction. |

---

## Standardized 6-Step Self-Test Checklist (`chanlun-bench` + `chanlun-108-canon-notes`)

Use this neutral, reproducible workflow to benchmark **any** ChanLun or market-structure implementation — your own script, a charting terminal export, or an optional local third-party adapter:

1. **Step 1 — Declare Grammar & Layer Contract:** Map every rule in your implementation against [`chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes) using three explicit columns: *Explicit Canon* (original text invariant), *Open Boundary* (unresolved edge case), and *Engineering Choice* (for example, strict old stroke vs. new stroke, tie-breaking, MACD warmup length).
2. **Step 2 — Pin Immutable Input Data:** Record exact OHLC adjustment mode (unadjusted / forward / backward), timezone, session boundary, missing-bar policy, and input file SHA-256 before running comparisons. Two engines cannot be fairly compared on mismatched feeds.
3. **Step 3 — Run Built-In Prefix Replay Baseline (`chanlun-bench`):** Execute the synthetic 40-fixture suite (`CLB-001`–`CLB-040`) and verify your Python wrapper under bar-by-bar `bars[:k+1]` truncation:
   ```bash
   pip install chanlun-bench==0.2.1
   chanlun-bench run --demo --output artifacts/demo_report
   chanlun-bench list-adapters
   ```
   Optional local adapters (`--adapter czsc`, `--adapter chanpy`) run strictly on your own machine with zero hardcoded third-party scores.
4. **Step 4 — Run Cross-Platform Dual-Snapshot CSV Audit:** For Tongdaxin (`GBK` / `GB18030` / `UTF-8`), TradingView Pine Script (Bar Replay), QMT/Ptrade, Backtrader, Freqtrade, or Pandas exports, capture an early cutoff snapshot `T0` (`bars[:K]`) and a later snapshot `T1` (`bars[:K+N]`), then diff the shared history `t <= cutoff`:
   ```bash
   chanlun-bench audit-csv --demo --output artifacts/csv_audit_demo
   chanlun-bench audit-csv --early snapshot_t0.csv --late snapshot_t1.csv --platform auto --strict-exit
   ```
   For zero-install inspection without Python, drag both CSV files into the local-only offline browser tool at [`https://chanproof.com/benchmarks/csv-check`](https://chanproof.com/benchmarks/csv-check) (zero bytes uploaded).
5. **Step 5 — Verify Dual Timestamps & Channel Separation:** Inspect any flagged `disappeared`, `backfilled`, `shifted`, `mutated`, or `causal_violation` row. Confirm `candidate` updates never mutate the `sealed` ledger and every confirmed record enforces `confirm_ts >= extreme_ts`.
6. **Step 6 — Seal Reproducible Evidence Bundle:** Archive the generated `scorecard.json` and `blind_commit_manifest.json` (`CHANPROOF_BLIND_COMMIT_V1`) and verify offline integrity with [`chanproof-verify`](https://github.com/ChanProof/chanproof-verify):
   ```bash
   pip install chanproof-verify
   chanproof-verify blind-reveal artifacts/demo_report/blind_commit_manifest.json --allow-demo-keys
   ```

---

## Companion Open-Source References

- [`ChanProof/chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes) — Bilingual L1–L6 original-canon boundary notes, misconception guides, and pure-vector SVG theorem cards.
- [`ChanProof/chanlun-bench`](https://github.com/ChanProof/chanlun-bench) (`v0.2.1`, [PyPI](https://pypi.org/project/chanlun-bench/)) — Zero-dependency `bars[:k+1]` causal replay referee, 40 deterministic synthetic edge-case fixtures, and `audit-csv` dual-snapshot engine.
- [`ChanProof/chanproof-verify`](https://github.com/ChanProof/chanproof-verify) ([PyPI](https://pypi.org/project/chanproof-verify/)) — Zero-dependency offline Ed25519 + SHA-256 notary chain and `CHANPROOF_BLIND_COMMIT_V1` verifier.
- [`ChanProof Learn Hub`](https://chanproof.com/learn?utm_source=github&utm_medium=docs&utm_campaign=awesome_chanlun&utm_content=neutral_handbook_en) & [`Engine Architecture Comparison`](https://chanproof.com/compare/chanlun-engines?utm_source=github&utm_medium=docs&utm_campaign=awesome_chanlun&utm_content=neutral_handbook_en).

---

*Disclaimer: This document is an AI-assisted open-source software-engineering reference maintained neutrally for reproducible research on ChanLun L1–L6 geometry and non-repainting verification. It does not evaluate investment performance, does not endorse or disparage any third-party author, and does not constitute investment advice (Not Financial Advice / NFA).*
