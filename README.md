# Awesome ChanLun (缠论) [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[ChanProof · awesome-chanlun](https://github.com/ChanProof/awesome-chanlun) · [Provenance / 来源](PROVENANCE.md) · CC0 1.0 · Credit is welcome and optional.

> A neutral, curated bilingual index of **ChanLun (缠论 / Chan Theory)** open-source quantitative engines, look-ahead bias benchmarks, cryptographic proof-verification tools, and original 108-lesson study resources.
>
> 一份中立、严谨的中英双语**缠论（Chan Theory / ChanLun）**开源生态导航：收录主流开源引擎、可视化工具、防未来函数基准测试、密码学存证验真协议及 108 课学习资源。

> **Scope & Compliance Notice / 收录边界与合规声明**
> - Educational and quantitative software-engineering reference only — **not investment advice, asset management, or copy-trading**.
> - No fabricated third-party benchmark scores and no return promises. Entries list verifiable public facts only.
> - Curated by [ChanProof](https://github.com/ChanProof) (`LIVE_TRADING_APPROVED = NO`, `real_capital_trades = 0`).

---

## Contents / 目录

- [Original Canon & Bilingual Study / 原著体系与双语学习](#original-canon--bilingual-study--原著体系与双语学习)
- [Open-Source Engines & Libraries / 开源缠论引擎与量化框架](#open-source-engines--libraries--开源缠论引擎与量化框架)
- [Visualization & Charting Tools / 可视化与看盘工具](#visualization--charting-tools--可视化与看盘工具)
- [Causal Replay & Look-Ahead Bias Benchmarks / 防未来函数基准与因果验证](#causal-replay--look-ahead-bias-benchmarks--防未来函数基准与因果验证)
- [Cryptographic Proof & Audit Trail Tools / 密码学存证与离线验真](#cryptographic-proof--audit-trail-tools--密码学存证与离线验真)
- [Methodology & Engine Comparisons / 方法论与客观对比](#methodology--engine-comparisons--方法论与客观对比)
- [Research Governance & Institutional DD / 研究治理与机构尽调参考](#research-governance--institutional-dd--研究治理与机构尽调参考)

---

## Original Canon & Bilingual Study / 原著体系与双语学习

- [ChanProof 108-Lesson Bilingual Academy](https://chanproof.com/academy) — Free Chinese + English index of all 108 Chan Theory lessons with structured summaries, original-text coordinates, and engineering notes. / 免费中英双语 108 课缠论学院索引与工程笔记。
- [ChanProof AI-Readable Index (`llms.txt`)](https://chanproof.com/llms.txt) — Concise machine-readable catalog of the 108-lesson curriculum, open verification tools, and public proof endpoints. ([Full version](https://chanproof.com/llms-full.txt))

---

## Open-Source Engines & Libraries / 开源缠论引擎与量化框架

These community frameworks are listed alphabetically/by primary ecosystem role with deep respect for their engineering contributions:

- [waditu/czsc](https://github.com/waditu/czsc) — Rust-accelerated Python ChanLun quantitative research and backtesting framework (`FX`, `BI`, `ZS`, signal/event pipeline) with deep Tushare ecosystem integration. / 基于 Rust 核心加速的 Python 缠论量化框架，生态完善、回测吞吐高。
- [Vespa314/chan.py](https://github.com/Vespa314/chan.py) — Comprehensive open-source Python framework covering Chan Theory morphology (fractals, strokes, segments, pivots) and multi-level interval nesting analysis. / 覆盖形态学、动力学与多级别区间套分析的经典开源 Python 框架。
- [yijixiuxin/chanlun-pro](https://github.com/yijixiuxin/chanlun-pro) — Multi-market ChanLun analysis and charting project built on Python with support for various market data adapters and strategy plugins. / 面向多市场的缠论分析与图表展示开源项目。
- [kldcty/ChanlunX](https://github.com/kldcty/ChanlunX) — Lightweight C++/indicator plugin ecosystem exploring ChanLun structural plotting for desktop charting software. / 面向桌面看盘软件的轻量化缠论指标插件实现。

> *Note*: Different engines deliberately make different engineering trade-offs between backtest speed, strict original-text fidelity, and online non-repainting guarantees. Always test an engine on your own data using prefix truncation (`bars[:k+1]`) before drawing research conclusions.

---

## Visualization & Charting Tools / 可视化与看盘工具

- [ibaihuo/chanvis](https://github.com/ibaihuo/chanvis) — Web-based ChanLun charting and visualization tool built for inspecting bars, fractals, strokes, and pivots interactively. / 面向 K 线、分型、笔与中枢交互查看的开源 Web 可视化工具。
- [ChanProof Dual-Line Verification Hall](https://chanproof.com/verify) — Browser-based offline verification interface for Proof-Ledger v1 bundles, Merkle inclusion proofs, and delayed unlock receipts. ([Zero-network standalone HTML](https://chanproof.com/verify/offline.html))

---

## Causal Replay & Look-Ahead Bias Benchmarks / 防未来函数基准与因果验证

- [ChanProof/chanlun-bench](https://github.com/ChanProof/chanlun-bench) — MIT-licensed bar-by-bar prefix-truncation (`bars[:k+1]`) look-ahead bias harness with 40 deterministic synthetic OHLCV edge-case fixtures grounded in public 108-lesson rules. Measures `retroactive_repaint_rate`, `disappeared_signal_rate`, `timestamp_shift_rate`, and `prefix_vs_full_divergence`. Includes optional local adapters for `czsc` and `chan.py` (no fabricated third-party scores).
  - Quick start: `chanlun-bench run --demo` (Python 3.10+, zero runtime dependencies)
- [ChanProof Public Benchmarks Hub](https://chanproof.com/benchmarks) — Bilingual overview of the causal-replay methodology, fixture categories, and reproducible scorecard format.

---

## Cryptographic Proof & Audit Trail Tools / 密码学存证与离线验真

- [ChanProof/chanproof-verify](https://github.com/ChanProof/chanproof-verify) — MIT-licensed zero-dependency offline verifier (pure-Python RFC 8032 Ed25519 fallback + optional `cryptography`/`PyNaCl`). Verifies dual-key Ed25519 signatures (publisher + independent Cloudflare Edge witness), canonical JSON byte parity, SHA-256 notary chains, Merkle inclusion proofs, and `CHANPROOF_BLIND_COMMIT_V1` two-phase blind commit/reveal manifests.
  - Quick start: `chanproof-verify demo` (Python 3.10+, zero runtime dependencies)
- [ChanProof SHA-256 Notary Ledger](https://chanproof.com/notary) — Append-only public commitment chain verifiable client-side via WebCrypto.
- [Public Pinned Ed25519 Witness Keys API](https://chanproof.com/api/proof/witness-keys) — Machine-readable key registry for independent third-party and AI-agent audits.

---

## Methodology & Engine Comparisons / 方法论与客观对比

- [ChanLun Engine Comparison (EN/ZH)](https://chanproof.com/compare/chanlun-engines) — Objective, non-promotional comparison of engineering design axes across `waditu/czsc`, `Vespa314/chan.py`, and ChanProof's strict causal-verification approach (zero fabricated third-party scores).
- [How Bar-by-Bar Prefix Truncation Catches Hidden Look-Ahead Bias](https://github.com/ChanProof/chanlun-bench/blob/main/METHODOLOGY.md) — Formal definitions of repainting metrics, synthetic dataset invariants, and blind-commit manifest hashing.
- [ChanProof Open Verification Protocol Spec](https://github.com/ChanProof/chanproof-verify/blob/main/docs/PROTOCOL_SPEC.md) — RFC-style specification for canonical JSON serialization, Merkle tree domain separation, and `CHANPROOF_BLIND_COMMIT_V1`.

---

## Research Governance & Institutional DD / 研究治理与机构尽调参考

- [Three-Ledger Open Research Archive](https://chanproof.com/research) — Permanently segregated retrospective backtest archive (Stage B), forward paper simulation, and live ledger status (`LIVE_TRADING_APPROVED = NO`, `real_capital_trades = 0`), with statistical caveats disclosed (PBO, DSR, and burned holdout notes).
- [Air-Gap Security & Compliance Charter](https://chanproof.com/charter) — Architectural isolation boundaries and global research red-lines.
- [Institutional Due Diligence & Weekly Digest](https://chanproof.com/partner) — B2B technical due diligence / read-only audit API inquiries (`ceo@chanproof.com`) for family offices, funds, and institutions, plus the free weekly verification digest for individual researchers.

---

## Contributing / 欢迎补充

Please see [CONTRIBUTING.md](CONTRIBUTING.md). Neutral, verifiable open-source projects, benchmarks, and educational resources are welcome via pull request.
