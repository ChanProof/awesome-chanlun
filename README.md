<p align="center">
  <a href="https://chanproof.com/academy?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=hero_banner">
    <img src="docs/assets/banner.png" alt="Awesome ChanLun (缠论) — Curated Bilingual Open-Source Directory" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://github.com/ChanProof"><b>ChanProof Org</b></a> ·
  <b>awesome-chanlun</b> ·
  <a href="https://github.com/ChanProof/chanlun-108-canon-notes">chanlun-108-canon-notes (108课原著边界)</a> ·
  <a href="https://github.com/ChanProof/chanlun-bench">chanlun-bench (防未来函数评测)</a> ·
  <a href="https://github.com/ChanProof/chanproof-verify">chanproof-verify (离线密码学验真)</a> ·
  <a href="https://chanproof.com/?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=top_nav">chanproof.com (官网)</a>
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC0%201.0-00E699.svg" alt="License: CC0 1.0" /></a>
  <a href="PROVENANCE.md"><img src="https://img.shields.io/badge/Provenance-Verified-00D8FF.svg" alt="Provenance" /></a>
  <a href="https://chanproof.com/academy?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=badge_academy"><img src="https://img.shields.io/badge/108%20Lessons-EN%20%2B%20%E4%B8%AD%E6%96%87-38BDF8.svg" alt="108 Lessons Bilingual" /></a>
  <img src="https://img.shields.io/badge/LIVE__TRADING__APPROVED-NO-64748B.svg" alt="Research Only" />
</p>

# Awesome ChanLun (缠论开源生态导航)

[ChanProof · awesome-chanlun](https://github.com/ChanProof/awesome-chanlun) · [中文导航 (`README.zh-CN.md`)](./README.zh-CN.md) · [Neutral L1–L6 Handbook (EN)](./docs/NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md) · [中立对照手册 (中文)](./docs/中立开源缠论L1_L6口径与防重绘对照手册_ZH.md) · [Provenance / 来源](PROVENANCE.md) · CC0 1.0 · Credit is welcome and optional.

> **Find the right ChanLun (缠论 / Chan Theory) open-source engine, visualization tool, look-ahead bias benchmark, cryptographic verifier, or 108-lesson study resource in 10 seconds.**  
> **10 秒找到靠谱的缠论开源工具**：中立收录主流开源引擎、看盘插件、防未来函数评测基准、密码学存证验真与 108 课双语学习资源。

---

## 10-Second Quick Pick / 10 秒按需求选工具

| Your Goal / 你的需求 | Recommended Open Tools / 推荐入口 | Why / 特点 |
| :--- | :--- | :--- |
| **Want fast Python/Rust backtesting** (想做缠论回测与因子研究) | [`waditu/czsc`](https://github.com/waditu/czsc) · [`Vespa314/chan.py`](https://github.com/Vespa314/chan.py) · [`yijixiuxin/chanlun-pro`](https://github.com/yijixiuxin/chanlun-pro) | Mature open-source engines with multi-market data & strategy ecosystems |
| **Want TradingView / Web / TDX charting** (想看盘画笔、段、中枢) | [`ibaihuo/chanvis`](https://github.com/ibaihuo/chanvis) · [`chan-structure-workstation`](https://github.com/JustinGongjj/chan-structure-workstation) · [`ChanlunX`](https://github.com/kldcty/ChanlunX) · [`rust-chan`](https://github.com/chan2zen/rust-chan) · [`chanlun_pine`](https://github.com/Ye-Yu-Mo/chanlun_pine) | Interactive Web, PWA, TradingView Pine v6 & desktop TDX plugins |
| **Want to catch look-ahead bias / repainting** (想抓出隐藏未来函数与事后重绘) | **[`ChanProof/chanlun-bench`](https://github.com/ChanProof/chanlun-bench)** (`v0.2.1`, `pip install chanlun-bench`) | Bar-by-bar `bars[:k+1]` causal replay referee + cross-platform (Tongdaxin / TradingView / Python) dual-snapshot CSV audit (`chanlun-bench audit-csv --demo`) |
| **Want to verify zero-hindsight proofs offline** (想离线验真、防马后炮) | **[`ChanProof/chanproof-verify`](https://github.com/ChanProof/chanproof-verify)** (`pip install chanproof-verify`) · [Web Verifier](https://chanproof.com/verify?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=quickpick_verify) | Zero-dependency pure-Python Ed25519 + SHA-256 notary chain + Merkle proof verifier |
| **Want structured 108-lesson study** (想系统读 108 课原著与工程注记) | **[`ChanProof/chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes)** · [`chanproof.com/learn`](https://chanproof.com/learn?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=quickpick_learn) · [108-Lesson Academy](https://chanproof.com/academy?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=quickpick_academy) · [`chzhshch-blog-site`](https://github.com/gavfu/chzhshch-blog-site) | Bilingual L1–L6 canon boundary cheatsheet, misconception comparisons, 108-lesson coordinates, glossary & original archive |

<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="ChanLun Open-Source Ecosystem Map" width="100%" />
</p>

> **Scope & Compliance Notice / 收录边界与合规声明**
> - Educational and quantitative software-engineering reference only — **not investment advice, asset management, or copy-trading**.
> - **Zero fabricated third-party scores** and zero return promises. Entries list verifiable public facts only.
> - Curated by [ChanProof](https://github.com/ChanProof) (`LIVE_TRADING_APPROVED = NO`, `real_capital_trades = 0`).

---

## Contents / 目录

- [Original Canon & Bilingual Study / 原著体系与双语学习](#original-canon--bilingual-study--原著体系与双语学习)
- [Open-Source Engines & Libraries / 开源缠论引擎与量化框架](#open-source-engines--libraries--开源缠论引擎与量化框架)
- [Visualization, Workstations & Terminal Plugins / 可视化、看盘工作台与终端插件](#visualization-workstations--terminal-plugins--可视化看盘工作台与终端插件)
- [Causal Replay & Look-Ahead Bias Benchmarks / 防未来函数基准与因果验证](#causal-replay--look-ahead-bias-benchmarks--防未来函数基准与因果验证)
- [Cryptographic Proof & Audit Trail Tools / 密码学存证与离线验真](#cryptographic-proof--audit-trail-tools--密码学存证与离线验真)
- [Methodology, Comparisons & Technical Articles / 方法论、客观对比与深度教程](#methodology-comparisons--technical-articles--方法论客观对比与深度教程)
- [Research Governance & Institutional DD / 研究治理与机构尽调参考](#research-governance--institutional-dd--研究治理与机构尽调参考)

---

## Original Canon & Bilingual Study / 原著体系与双语学习

- **[ChanProof/chanlun-108-canon-notes](https://github.com/ChanProof/chanlun-108-canon-notes)** (`MIT`) — Bilingual L1–L6 original-canon boundary cheatsheet (inclusion, fractals, strokes, characteristic-sequence segments, pivot core intervals) and common misconception comparisons grounded in the public *108 Lessons*, paired with [`chanproof.com/learn`](https://chanproof.com/learn?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=canon_learn). / 中英双语 L1–L6 原著边界速查表与常见误区对照，清晰区分原著明文、未决边界与工程口径，配套 `chanproof.com/learn`。
- [ChanProof 108-Lesson Bilingual Academy](https://chanproof.com/academy?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=canon_academy) — Free Chinese + English index of all 108 Chan Theory lessons with structured takeaways, original-text coordinates, and engineering notes. / 免费中英双语 108 课缠论学院索引与工程笔记。
- [ChanProof Core Axioms Cheatsheet & Glossary](https://chanproof.com/cheatsheet?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=canon_cheatsheet) — Concise reference for K-bar inclusion, fractals, strokes, segments, pivots, and divergence definitions ([Glossary](https://chanproof.com/glossary?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=canon_glossary)). / 缠论包含关系、分型、笔、段、中枢与背驰速查表与术语词典。
- [gavfu/chzhshch-blog-site](https://github.com/gavfu/chzhshch-blog-site) — Open-source static archive of original *Chan Zhong Shuo Chan* blog posts for offline reading and textual verification. / 开源缠中说禅博客原文归档站点，便于原文查证与离线阅读。
- [ChanProof AI-Readable Index (`llms.txt`)](https://chanproof.com/llms.txt) — Machine-readable catalog of the 108-lesson curriculum, open verification tools, and public proof endpoints ([Full version](https://chanproof.com/llms-full.txt)). / 面向 AI Agent 与研究脚本的缠论规范索引。

---

## Open-Source Engines & Libraries / 开源缠论引擎与量化框架

Community frameworks are listed neutrally with deep respect for their long-term engineering contributions:

- [waditu/czsc](https://github.com/waditu/czsc) (`Rust` / `Python`) — Rust-accelerated Python ChanLun quantitative research and backtesting framework (`FX`, `BI`, `ZS`, signal/event pipeline) with deep Tushare and China market data integration. / 基于 Rust 核心加速的 Python 缠论量化框架，生态完善、回测吞吐高。
- [Vespa314/chan.py](https://github.com/Vespa314/chan.py) (`Python`, `MIT`) — Comprehensive open-source Python framework covering Chan Theory morphology (fractals, strokes, segments, pivots), dynamics, multi-level interval nesting, and plotting. / 覆盖形态学、动力学、多级别区间套分析与绘图的经典开源 Python 框架。
- [yijixiuxin/chanlun-pro](https://github.com/yijixiuxin/chanlun-pro) (`Python`, `Apache-2.0`) — Multi-market ChanLun analysis and charting project built on Python with support for various market data adapters and strategy plugins. / 面向多市场的缠论分析、图表展示与策略插件开源项目。
- [YuYuKunKun/chanlun.py](https://github.com/YuYuKunKun/chanlun.py) (`Python`) — 108-lesson stroke/segment/pivot implementation combining TradingView frontend visualization with Backtrader backtesting workflows. / 围绕《教你炒股票 108 课》笔、线段、中枢识别并结合 TradingView 与 Backtrader 的开源实现。
- [liverpooler001/chanlun-02](https://github.com/liverpooler001/chanlun-02) (`Python`) — Self-checking 108-lesson implementation covering strokes, segments, pivots, 9-segment upgrades, and three buy/sell point types with concept cards and TradingView scripts. / 覆盖笔、线段、中枢、9 段升级与三类买卖点的可自检开源实现。

> *Engineering Note / 工程提醒*: Different engines intentionally trade off backtest throughput, strict original-text fidelity, and online non-repainting guarantees. Always test any engine with prefix truncation (`bars[:k+1]`) before trusting backtest results.

---

## Visualization, Workstations & Terminal Plugins / 可视化、看盘工作台与终端插件

- [ibaihuo/chanvis](https://github.com/ibaihuo/chanvis) (`Vue`, `BSD-3-Clause`) — Interactive web frontend/backend built on TradingView local SDK for inspecting bars, fractals, strokes, and pivots. / 基于 TradingView 本地 SDK 的开源前后端缠论交互可视化工具。
- [JustinGongjj/chan-structure-workstation](https://github.com/JustinGongjj/chan-structure-workstation) (`JavaScript`) — Dependency-free JavaScript Chan Theory structure engine and multi-market workstation (A-shares / HK / US / crypto) with teaching annotations and mobile PWA. / 零依赖 JS 缠论结构引擎与多市场教学看盘工作台（支持移动端 PWA）。
- [kldcty/ChanlunX](https://github.com/kldcty/ChanlunX) (`C++`, `MIT`) — Lightweight C++ desktop charting indicator plugin for Tongdaxin (通达信) structural plotting. / 面向通达信等桌面看盘软件的 C++ 轻量化缠论指标插件。
- [chan2zen/rust-chan](https://github.com/chan2zen/rust-chan) (`Rust`, `MIT`) — Rust implementation of a Tongdaxin (通达信) ChanLun structural charting plugin. / 使用 Rust 编写的通达信缠论可视化插件。
- [Ye-Yu-Mo/chanlun_pine](https://github.com/Ye-Yu-Mo/chanlun_pine) (`Pine Script v6`, `GPL-3.0`) — Full-pipeline TradingView Pine Script v6 ChanLun indicator covering inclusion merging, fractals, strokes, pivots, divergence, and buy/sell markers. / TradingView Pine Script v6 全链路缠论指标脚本。
- [ChanProof Dual-Line Verification Hall](https://chanproof.com/verify?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=viz_verify) — Browser-based offline verification interface for Proof-Ledger bundles, Merkle inclusion proofs, and delayed unlock receipts ([Standalone zero-network HTML](https://chanproof.com/verify/offline.html?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=viz_offline_html)). / 浏览器零安装 WebCrypto 离线验真界面。

---

## Causal Replay & Look-Ahead Bias Benchmarks / 防未来函数基准与因果验证

- **[ChanProof/chanlun-bench](https://github.com/ChanProof/chanlun-bench)** (`v0.2.1`, `Python`, `MIT`, [PyPI](https://pypi.org/project/chanlun-bench/)) — Zero-dependency bar-by-bar prefix-truncation (`bars[:k+1]`) look-ahead bias referee with 40 deterministic synthetic OHLCV edge-case fixtures grounded in public 108-lesson rules. Measures `retroactive_repaint_rate`, `disappeared_signal_rate`, `timestamp_shift_rate`, and `prefix_vs_full_divergence`. Also includes `audit-csv` for cross-platform dual-snapshot CSV repainting checks (Tongdaxin, TradingView, Python exports). Ships optional local adapters for `czsc` and `chan.py` (zero fabricated third-party scores).
  - **10-Second Run**: `pip install chanlun-bench && chanlun-bench run --demo`
  - **Cross-Platform CSV Audit**: `chanlun-bench audit-csv --demo` (compare an earlier snapshot vs. a later snapshot to catch retroactive repainting, disappearances, backfills, and timestamp shifts / 跨平台 CSV 双快照防重绘体检)
- [ChanProof Public Benchmarks Hub](https://chanproof.com/benchmarks?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=bench_hub) — Bilingual overview of the causal-replay methodology, 8 geometric edge categories, and verifiable scorecard format. / 防未来函数评测方法论、8 大几何边界分类与评分卡规范专题页。

---

## Cryptographic Proof & Audit Trail Tools / 密码学存证与离线验真

- **[ChanProof/chanproof-verify](https://github.com/ChanProof/chanproof-verify)** (`Python`, `MIT`, [PyPI](https://pypi.org/project/chanproof-verify/)) — Zero-dependency offline verifier (built-in pure-Python RFC 8032 Ed25519 + optional `cryptography`/`PyNaCl`). Independently audits dual-key Ed25519 signatures (publisher + independent Cloudflare Edge witness), canonical JSON byte parity, SHA-256 notary chains, Merkle inclusion proofs, and `CHANPROOF_BLIND_COMMIT_V1` two-phase blind commit/reveal manifests.
  - **10-Second Run**: `pip install chanproof-verify && chanproof-verify demo`
- [ChanProof SHA-256 Notary Ledger](https://chanproof.com/notary?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=crypto_notary) — Append-only public commitment chain verifiable client-side via WebCrypto. / 浏览器端可直接重算校验的只追加 SHA-256 公证链。
- [Public Pinned Ed25519 Witness Keys API](https://chanproof.com/api/proof/witness-keys) — Machine-readable key registry for third-party auditors and AI agents. / 供外部审计与 AI Agent 直连核验的公开固定公钥接口。

---

## Methodology, Comparisons & Technical Articles / 方法论、客观对比与深度教程

- **[Neutral Open-Source ChanLun L1–L6 Benchmark Handbook (EN)](./docs/NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md)** — Neutral engineering taxonomy covering L1 inclusion order, L2 strict old vs. new strokes & intra-stroke breaks, L3 feature-sequence gaps, L4/L5 pivot merging & recursion, and L6 objective MACD comparisons, plus a standardized 6-step self-test checklist using `chanlun-bench` and `chanlun-108-canon-notes`.
- **[中立开源缠论 L1–L6 口径与防重绘对照手册（中文）](./docs/中立开源缠论L1_L6口径与防重绘对照手册_ZH.md)** — 完整中文对照版：五大工程口径分叉类别与 6 步可复现自检清单（零拉踩、零捏造第三方跑分）。
- [ChanLun Engine Design Comparison (EN/ZH)](https://chanproof.com/compare/chanlun-engines?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=method_compare) — Objective comparison of design axes across `waditu/czsc`, `Vespa314/chan.py`, and strict causal verification (zero fabricated third-party scores). / 主流缠论开源引擎工程架构维度客观横评。
- [Causal Replay Methodology (`METHODOLOGY.md`)](https://github.com/ChanProof/chanlun-bench/blob/main/METHODOLOGY.md) — Formal definitions of repainting metrics, synthetic dataset invariants, and blind-commit manifest hashing. / 逐根截断重绘率指标与盲提交规范定义。
- [Open Verification Protocol Spec (`PROTOCOL_SPEC.md`)](https://github.com/ChanProof/chanproof-verify/blob/main/docs/PROTOCOL_SPEC.md) — RFC-style specification for canonical JSON serialization, Merkle tree domain separation, and `CHANPROOF_BLIND_COMMIT_V1`. / 开源密码学验真协议完整技术规范。
- [Dev.to: Detecting Look-Ahead Bias in Chan Theory Engines (EN)](https://dev.to/chanproof/detecting-look-ahead-bias-in-chan-theory-chanlun-quantitative-engines-a-causal-replay--18hk) — Hands-on walkthrough using `chanlun-bench` prefix truncation.
- [Dev.to: Building a Zero-Dependency Offline Ed25519 Audit Trail in Python (EN)](https://dev.to/chanproof/building-a-zero-dependency-offline-ed25519-sha-256-pre-trade-audit-trail-in-python-5f72) — How pure-Python RFC 8032 + blind pre-commit eliminates hindsight bias.
- [Dev.to: How to Actually Test for Non-Repainting Indicators (Tongdaxin, TradingView Pine & Python)](https://dev.to/chanproof/how-to-actually-test-for-non-repainting-indicators-a-neutral-guide-for-tongdaxin-tradingview-4e58) — Neutral cross-platform guide to dual-snapshot CSV and prefix-replay verification across Tongdaxin, TradingView Pine, and Python workflows.

---

## Research Governance & Institutional DD / 研究治理与机构尽调参考

- [Three-Ledger Open Research Archive](https://chanproof.com/research?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=gov_research) — Permanently segregated retrospective backtest archive (Stage B), forward paper simulation, and live ledger status (`LIVE_TRADING_APPROVED = NO`, `real_capital_trades = 0`), with full statistical caveats disclosed.
- [Air-Gap Security & Compliance Charter](https://chanproof.com/charter?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=gov_charter) — Architectural isolation boundaries and global research red-lines.
- [Institutional Due Diligence & Weekly Digest](https://chanproof.com/partner?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=gov_partner) — B2B technical due diligence & read-only audit API inquiries (`ceo@chanproof.com`), plus the free weekly verification digest for individual researchers.

---

## Contributing / 欢迎提交新项目

Have a verifiable open-source ChanLun repository, benchmark, or free study resource?  
Open a Pull Request or use our [Suggest a Resource issue form](https://github.com/ChanProof/awesome-chanlun/issues/new?template=suggest_resource.yml). See [CONTRIBUTING.md](CONTRIBUTING.md) for neutral inclusion criteria.

---

<p align="center">
  <b>ChanProof Open Research Lab</b> ·
  <a href="https://chanproof.com/?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun&utm_content=footer_home">Website</a> ·
  <a href="https://github.com/ChanProof/chanlun-108-canon-notes">chanlun-108-canon-notes</a> ·
  <a href="https://github.com/ChanProof/chanlun-bench">chanlun-bench</a> ·
  <a href="https://github.com/ChanProof/chanproof-verify">chanproof-verify</a> ·
  <a href="https://www.youtube.com/@chanproof-chanlun-lianghua">YouTube</a> ·
  <a href="https://x.com/Vincent14877">X</a> ·
  <a href="https://discord.gg/HkUTArYXQy">Discord</a>
</p>
