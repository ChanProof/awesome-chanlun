<p align="center">
  <a href="https://chanproof.com/academy?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun_zh&utm_content=hero_banner">
    <img src="docs/assets/banner.png" alt="Awesome ChanLun 缠论开源生态导航" width="100%" />
  </a>
</p>

<p align="center">
  <a href="./README.md"><b>English README</b></a> ·
  <b>awesome-chanlun（中文导航）</b> ·
  <a href="https://github.com/ChanProof/chanlun-108-canon-notes">chanlun-108-canon-notes</a> ·
  <a href="https://github.com/ChanProof/chanlun-bench">chanlun-bench</a> ·
  <a href="https://github.com/ChanProof/chanproof-verify">chanproof-verify</a> ·
  <a href="https://chanproof.com/?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun_zh&utm_content=top_nav">chanproof.com</a>
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC0%201.0-00E699.svg" alt="License: CC0 1.0" /></a>
  <a href="PROVENANCE.md"><img src="https://img.shields.io/badge/Provenance-Verified-00D8FF.svg" alt="Provenance" /></a>
  <img src="https://img.shields.io/badge/LIVE__TRADING__APPROVED-NO-64748B.svg" alt="Research Only" />
</p>

# Awesome ChanLun（缠论开源生态导航）

[English Version (`README.md`)](./README.md) · [中立 L1–L6 口径与防重绘对照手册](./docs/中立开源缠论L1_L6口径与防重绘对照手册_ZH.md) · [Neutral Benchmark Handbook (EN)](./docs/NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md) · [来源校验](PROVENANCE.md) · CC0 1.0

> **10 秒找到靠谱的缠论开源工具**：中立收录主流开源引擎、看盘插件、L1–L6 口径对照手册、防未来函数评测基准、离线密码学验真与《108 课》双语学习资源。

---

## 10 秒按需求选工具

| 你的需求 | 推荐入口 | 核心特点 |
| :--- | :--- | :--- |
| **做缠论回测与因子研究** | [`waditu/czsc`](https://github.com/waditu/czsc) · [`Vespa314/chan.py`](https://github.com/Vespa314/chan.py) · [`yijixiuxin/chanlun-pro`](https://github.com/yijixiuxin/chanlun-pro) | 生态成熟的开源量化引擎，支持多市场数据与策略管线 |
| **看盘画笔、段、中枢** | [`ibaihuo/chanvis`](https://github.com/ibaihuo/chanvis) · [`chan-structure-workstation`](https://github.com/JustinGongjj/chan-structure-workstation) · [`ChanlunX`](https://github.com/kldcty/ChanlunX) · [`rust-chan`](https://github.com/chan2zen/rust-chan) · [`chanlun_pine`](https://github.com/Ye-Yu-Mo/chanlun_pine) | 覆盖 Web、PWA、TradingView Pine v6 与桌面通达信插件 |
| **先对清 L1–L6 工程口径分叉** | **[中立开源缠论 L1–L6 口径与防重绘对照手册](./docs/中立开源缠论L1_L6口径与防重绘对照手册_ZH.md)** · **[EN Handbook](./docs/NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md)** | 零拉踩梳理包含顺序、老笔/新笔、特征序列缺口、中枢合并与 MACD 客观对比五大分叉 + 6 步自测清单 |
| **抓出隐藏未来函数与事后重绘** | **[`ChanProof/chanlun-bench`](https://github.com/ChanProof/chanlun-bench)**（`v0.2.1`，`pip install chanlun-bench`） | 零依赖 `bars[:k+1]` 逐根回放裁判 + 跨平台（通达信 / TradingView / Python）双快照 CSV 体检 |
| **离线验真、防马后炮** | **[`ChanProof/chanproof-verify`](https://github.com/ChanProof/chanproof-verify)** · [网页验真厅](https://chanproof.com/verify?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun_zh&utm_content=quickpick_verify) | 纯 Python RFC 8032 Ed25519 + SHA-256 公证链与 Merkle 证明离线验真 |
| **系统读《108 课》原著边界** | **[`ChanProof/chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes)** · [`chanproof.com/learn`](https://chanproof.com/learn?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun_zh&utm_content=quickpick_learn) · [`chzhshch-blog-site`](https://github.com/gavfu/chzhshch-blog-site) | 双语 L1–L6 原著明文、未决边界与工程口径对照，附纯矢量 SVG 定理卡 |

<p align="center">
  <img src="docs/assets/ecosystem-map.png" alt="缠论开源生态全景图" width="100%" />
</p>

> **收录边界与合规声明**：本索引仅作教学与量化软件工程参考，**不构成投资建议**，**不捏造任何第三方跑分**，不作收益承诺；`LIVE_TRADING_APPROVED = NO`，`real_capital_trades = 0`。内容由 **AI 辅助** 维护与核对。

---

## 中立技术手册与评测基准

- **[中立开源缠论 L1–L6 口径与防重绘对照手册（中文）](./docs/中立开源缠论L1_L6口径与防重绘对照手册_ZH.md)** — 系统对比 L1 包含顺序、L2 老笔/新笔与笔破坏、L3 特征序列缺口、L4 中枢合并与级别递归、L6 MACD 客观对比五大维度，并给出基于 `chanlun-bench` + `chanlun-108-canon-notes` 的 6 步标准自测清单。
- **[Neutral Open-Source ChanLun L1–L6 Benchmark Handbook（EN）](./docs/NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md)** — Complete English engineering taxonomy and reproducible 6-step verification checklist.
- **[`ChanProof/chanlun-bench`](https://github.com/ChanProof/chanlun-bench)**（`v0.2.1`）— 运行 `pip install chanlun-bench && chanlun-bench run --demo` 或 `chanlun-bench audit-csv --demo`；亦提供零安装纯本地浏览器版 [CSV 防重绘检查页](https://chanproof.com/benchmarks/csv-check)。
- **[`ChanProof/chanproof-verify`](https://github.com/ChanProof/chanproof-verify)** — 离线验证 `CHANPROOF_BLIND_COMMIT_V1` 盲提交指纹清单与双公钥签名。
- **[主仓开源引擎工程维度对比](https://chanproof.com/compare/chanlun-engines?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun_zh&utm_content=method_compare)** — 面向架构决策的客观对比视图。

---

## 社区开源项目索引（摘要）

所有项目均按公开可核实信息中立收录，完整英文说明见 [`README.md`](./README.md)：

- **开源引擎**：[`waditu/czsc`](https://github.com/waditu/czsc)（Rust / Python）、[`Vespa314/chan.py`](https://github.com/Vespa314/chan.py)（Python）、[`yijixiuxin/chanlun-pro`](https://github.com/yijixiuxin/chanlun-pro)（Python）、[`YuYuKunKun/chanlun.py`](https://github.com/YuYuKunKun/chanlun.py)（Python）、[`liverpooler001/chanlun-02`](https://github.com/liverpooler001/chanlun-02)（Python）。
- **可视化与终端插件**：[`ibaihuo/chanvis`](https://github.com/ibaihuo/chanvis)（Vue）、[`JustinGongjj/chan-structure-workstation`](https://github.com/JustinGongjj/chan-structure-workstation)（JS / PWA）、[`kldcty/ChanlunX`](https://github.com/kldcty/ChanlunX)（C++ 通达信插件）、[`chan2zen/rust-chan`](https://github.com/chan2zen/rust-chan)（Rust 通达信插件）、[`Ye-Yu-Mo/chanlun_pine`](https://github.com/Ye-Yu-Mo/chanlun_pine)（TradingView Pine v6）。
- **原著学习与归档**：[`ChanProof/chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes)、[`gavfu/chzhshch-blog-site`](https://github.com/gavfu/chzhshch-blog-site)、[ChanProof 108 课双语学院](https://chanproof.com/academy?utm_source=github&utm_medium=readme&utm_campaign=awesome_chanlun_zh&utm_content=canon_academy)。

---

## 贡献与协议

欢迎通过 Pull Request 或 [资源推荐表单](https://github.com/ChanProof/awesome-chanlun/issues/new?template=suggest_resource.yml) 提交可核实的开源缠论项目或免费学习资料，详见 [`CONTRIBUTING.md`](./CONTRIBUTING.md)。本索引以 CC0 1.0 发布，所链接项目各自保留原开源协议。
