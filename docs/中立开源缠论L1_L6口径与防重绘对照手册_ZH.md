# 中立开源缠论 L1–L6 口径与防重绘对照手册

[English Handbook (NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md)](./NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md) · [返回英文首页 `README.md`](../README.md) · [返回中文首页 `README.zh-CN.md`](../README.zh-CN.md)

> **中立性与治理声明**
> - **纯学术与软件工程对照**：本手册客观梳理开源社区与常见量化终端在缠论 L1–L6 实现中常见的**工程口径类别**与**可复现自检方法**，**绝不贬低、攻击任何第三方开源作者，绝不发布未经本机核实或捏造的第三方跑分**。
> - **边界范围**：仅覆盖已封板的 **L1–L6 客观几何结构** 与 **因果防重绘验证**，不涉及 L6 以上的信号生成或交易指令。
> - **治理状态**：`LIVE_TRADING_APPROVED = NO` · `real_capital_trades = 0`。内容由 **AI 辅助** 整理校验，仅供学习与量化软件工程参考，**不构成任何投资建议（非投资建议）**。

---

## 为什么两套认真的缠论实现，画出来的图经常不一样？

在比较通达信指标插件、TradingView Pine Script 脚本，以及 [`waditu/czsc`](https://github.com/waditu/czsc)、[`Vespa314/chan.py`](https://github.com/Vespa314/chan.py)、[`yijixiuxin/chanlun-pro`](https://github.com/yijixiuxin/chanlun-pro)、[`YuYuKunKun/chanlun.py`](https://github.com/YuYuKunKun/chanlun.py)、[`liverpooler001/chanlun-02`](https://github.com/liverpooler001/chanlun-02) 等优秀开源框架时，图形差异通常并非源于粗心错误，而是来自两类正当的工程分叉：

1. **规则口径分叉**：《缠中说禅 108 课》原文在某些边界处留白，或社区在工程上主动选用更灵敏的放宽口径（例如宽松新笔 vs 严格老笔）。
2. **因果状态机分叉**：系统是将尚未走完的候选形态实时覆写展示，还是将“观察态”与“已封板态”物理隔离、严格等待右侧确认柱收盘后才锁定记录。

本手册借助 [`chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes) 与 [`chanlun-bench`](https://github.com/ChanProof/chanlun-bench)（`v0.2.1`），把这些分叉摊在桌面上，方便研究者用同一把尺子自测自己的实现。

---

## 官方已封板 L1–L6 六层结构对照基准

为避免跨仓交流时层号错位，本手册统一采用 [`ChanProof`](https://github.com/ChanProof) 已封板的六层编号：

| 层级 | 官方六层定义 | 对应公开课次 | 核心工程分叉点 |
| :---: | :--- | :--- | :--- |
| **L1** | **包含与分型** | 第 62、65 课 | 包含合并顺序、初始方向种子、等高等低界定与右柱确认时间戳。 |
| **L2** | **成笔** | 第 62、65、77 课 | 严格老笔（`>= 1` 根独立过渡合并柱、极值跨度 `>= 5`、`3+1+3 >= 7` 全成员）vs 宽松新笔。 |
| **L3** | **线段与特征序列** | 第 67、71、79 课 | 特征序列自身包含合并、第一类无缺口 vs 第二类有缺口反抽确认。 |
| **L4** | **中枢** | 第 18、20 课 | 三段首尾相连连续次级别 `[ZD = max(低), ZG = min(高)]`（`ZD <= ZG`）核心区间锁死。 |
| **L5** | **走势类型与同级别分解** | 第 17、20、29、63、64 课 | 盘整（单中枢）vs 趋势（双以上无重叠中枢）及递归/同级别切分。 |
| **L6** | **MACD 客观动能对比** | 第 24、25、29 课 | EMA 预热长度、柱面积之和 vs 单柱峰值、完整封板段对齐（纯客观度量）。 |

---

## 五大工程口径分叉维度（纯中立分类对照）

以下表格仅讨论**通用工程实现类别**与**自检思路**，不对任何具体第三方项目作未核实定性。

### 1. L1 · 包含处理顺序、初始极性与分型边界

| 分叉子维度 | 口径类别 A | 口径类别 B | 下游图形差异 | 可复现自检范围 |
| :--- | :--- | :--- | :--- | :--- |
| **合并扫描方向** | 严格按时间从左向右单向流式合并（第 65 课）。 | 每次取固定滑窗重算，或从最新 K 线向左倒推合并。 | 包含合并**不满足结合律**；窗口左端裁剪或反向扫描会翻转合并极性，造成合并柱数量与分型整体漂移。 | `CLB-001`–`CLB-005`（`kline_inclusion`）＋左端截断对比。 |
| **初始方向种子** | 等到第一组无包含关系的上升或下降相邻柱再确立方向。 | 索引 `0 -> 1` 平盘或互包时默认按向上处理。 | 当行情起点连续平盘或嵌套包含时，首段合并序列可能出现分歧。 | 构造起手连续平盘与嵌套包含测试序列。 |
| **等高 / 等低边界** | 严格不等号（`>` 与 `<`），剔除并列高点/低点。 | 放宽为 `>=` / `<=` 或先合并相等极值。 | 窄幅震荡区中候选顶底分型的密集程度不同。 | `CLB-006`–`CLB-010`（`fractal_boundary`）。 |
| **事件时间戳** | 双时间戳：分别记录极值发生点 `extreme_k` 与右柱收盘确认锁点 `confirm_k`（满足 `extreme_k < confirm_k`，且在 `birth_k = confirm_k <= k` 处释放）。 | 单时间戳：仅把记录戳写在 `extreme_k` 位置，却依赖后续右柱确认。 | 单时间戳图面美观，但在 `bars[:k+1]` 前缀回放中将记录倒填到确认前（`record_ts < confirm_ts`），引发 `birth_k > k` 前视索引违例或 `audit-csv` 补填（`backfilled`）；若出现 `confirm_ts < ts` 倒置则直接触发 `causal_order_violation`。 | `chanlun-bench audit-csv` 双时刻快照体检。 |

### 2. L2 · 严格老笔、宽松新笔与笔破坏处理

| 分叉子维度 | 口径类别 A（严格老笔 / 严格笔） | 口径类别 B（宽松新笔 / 工程变体） | 权衡与中立说明 | 可复现自检范围 |
| :--- | :--- | :--- | :--- | :--- |
| **合并柱最小间距** | 第 62/77 课严格老笔：顶底分型之间至少保留 **`>= 1` 根独立过渡合并柱**，等价于极值含首尾 **`>= 5` 根合并柱跨度**、双分型加中间独立柱 **`>= 7` 根全成员合并柱（`3+1+3`）**。 | 宽松新笔：取消独立过渡合并柱要求（允许 4 根合并柱跨度成笔，部分实现叠加原始 K 线数量阈值）。 | 严格老笔贴近原著并过滤微噪；新笔响应更快、更贴合短周期观察。**只要提前明示口径，两种皆为正当工程选择**；严禁把新笔表述成原著老笔。 | `CLB-011`–`CLB-015`（`stroke_bar_count`）。 |
| **共用 K 线禁令** | 严格不共用：顶分型三根合并柱与底分型三根合并柱成员交集为空。 | 仅检查极值间隔而忽略左右翼合并柱重叠。 | 急跌急拉 V 型反转处是否立刻成笔差异显著。 | 急转折与紧凑分型样本（`CLB-006`–`CLB-015`）。 |
| **笔破坏与延伸覆写** | 候选未封板笔可随新高/新低延伸，但已封板历史笔只追加不删改。 | 在单一可变对象上就地修改上一笔终点坐标。 | 更新“候选态”属于正常生长；回改或抹除“已确认态”会拉高 `disappeared_signal_rate`。 | `bars[:k+1]` 逐根回放分离检查候选态与封板态。 |

### 3. L3 · 线段特征序列缺口与两类终结状态

| 分叉子维度 | 口径类别 A（无缺口 / 有缺口双态） | 口径类别 B（简化单态 / 破极值直断） | 下游图形差异 | 可复现自检范围 |
| :--- | :--- | :--- | :--- | :--- |
| **特征序列自身包含** | 先对标准特征序列（`S_1, S_2, ...`）独立执行从左向右包含合并，再判分型（第 67/71 课）。 | 跳过特征序列包含处理，直接用原始笔极值判转折。 | 遇大幅回调包含时，线段转折位置可能错开。 | `CLB-021`–`CLB-025`（`feature_sequence`）。 |
| **缺口二次确认** | 第一类（无缺口）反抽分型即封板；第二类（特征序列元素一与元素二之间存在缺口）保持观察态，等待反向特征序列成底/顶分型后再锁死。 | 只要单笔跌破前低或升破前高即立即切断旧线段。 | 简化判定响应快，但遇诱空/诱多拉回时更容易半路翻案。 | `CLB-026`–`CLB-030`（`segment_destruction`）。 |
| **观察态与封板态分离** | 显式区分 `pending_break_watch` 与 `sealed_segment_end`，仅封板结果输入 L4 中枢计算。 | 图表与数据流共用同一条实时折线，失效时直接平移端点。 | 共用折线在回看历史时难以辨识曾经出现过的失败转折。 | 含缺口反抽样本的双快照 CSV 比对。 |

### 4. L4 / L5 · 中枢合并、级别递归与同级别分解

| 分叉子维度 | 口径类别 A（严格三段连通核心） | 口径类别 B（滑动包络 / 启发式合并） | 下游图形差异 | 可复现自检范围 |
| :--- | :--- | :--- | :--- | :--- |
| **核心区间与外包络** | 严格按第 18/20 课计算 **`[ZD = max(低), ZG = min(高)]`**（`ZD <= ZG`），输入必须为**三段首尾相连的连续次级别走势/笔**（例如：`[100, 110]`、`[102, 110]`、`[102, 112]` 得到核心 `[ZD=102, ZG=110]`）。 | 按最近 N 笔滚动更新极值包络 `[DD = min(低), GG = max(高)]`，或用无连通前提的三根区间强行取交集。 | 滚动箱体边界会随新 K 线持续漂移；锁定核心 `[ZD, ZG]` 在第三段封板后恒定不变。 | `CLB-031`–`CLB-035`（`pivot_extension_expansion`）。 |
| **延伸、升级与扩张** | 清晰区分延伸（回归核心区）、九段升级、扩张（外包络 `[DD, GG]` 相触）与新生（完全分离）。 | 只要波动毛刺接近或间隔不超过固定柱数便合并为同一矩形框。 | 直接改变 L5 中“盘整（1 个中枢）”与“趋势（2 个以上不重叠中枢）”的分类计数。 | 多中枢扩张与九段演化样本（`CLB-031`–`CLB-035`）。 |
| **严格递归与固定周期近似** | 按 `f_1 -> f_2 -> f_3` 结构递归（第 63–64 课）或显式声明同级别分解切分原则。 | 工程上用固定周期倍数近似对应（如 5 分钟笔近似 30 分钟段）。 | 固定周期近似便于对齐多图看盘软件；严格递归更能保持跨品种级别闭合一致。 | 跨周期 `close_ts` 对齐与收盘锁检验。 |

### 5. L6 · MACD 客观动能对比

> *边界提示*：本手册中的 L6 仅讨论**可复算的客观数学指标对比**，不包含任何自动交易信号、点位预测或收益判断。

| 分叉子维度 | 口径类别 A | 口径类别 B | 对可复现性的影响 |
| :--- | :--- | :--- | :--- |
| **EMA 预热窗口** | 固定并记录 `EMA(12, 26, 9)` 的统一预热长度（写入配置元数据）。 | 随每次查询起止日截取短窗口重新起算 EMA。 | 起点平移会导致早期 DIF/DEA 数值与回拉零轴判定漂移。 |
| **力度度量口径** | 完整已封板同级别段内连续红/绿柱面积绝对值之和。 | 段内单根最高红/绿柱峰值高度。 | 尖峰急涨与缓步放量在“峰值法”和“面积法”下可能得出相反排序。 |
| **截断与完整段对齐** | 仅在两段均已因果封板后对比（若当下段未走完，明确标为 `in_progress`）。 | 直接拿尚未走完的半程面积去和前一段完整面积比较。 | 半程样本天然偏小，容易造成早期误判。 |
| **回抽零轴判据** | 明确记录“靠近零轴”的量化阈值定义。 | 依靠肉眼观感判断“差不多贴近零轴”。 | 主观阈值无法实现跨语言与跨脚本的确定性复现。 |

---

## 标准化 6 步自测清单（`chanlun-bench` + `chanlun-108-canon-notes`）

无论自测自研脚本、终端指标导出，还是本机可选第三方适配器，都可按以下六步形成可复查报告：

1. **第 1 步 · 写明语法与层号契约**：对照 [`chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes) 的三栏分类，逐条标注 *原著明文*、*未决边界* 与 *工程选择*（例如采用老笔还是新笔、并列极值处理与 EMA 预热长度）。
2. **第 2 步 · 锁定输入行情快照指纹**：在对比前固定复权方式（不复权/前复权/后复权）、时区、交易时段边界、缺失 K 线规则与原始文件 SHA-256；输入源不同时，结构差异无从归因。
3. **第 3 步 · 跑通前缀回放基线（`chanlun-bench`）**：先运行 40 组确定性边界样本（`CLB-001`–`CLB-040`），再为待测实现接入 `bars[:k+1]` 逐根截断封装：
   ```bash
   pip install chanlun-bench==0.2.1
   chanlun-bench run --demo --output artifacts/demo_report
   chanlun-bench list-adapters
   ```
   可选本地适配器（`--adapter czsc`、`--adapter chanpy`）均由使用者在自己机器上独立运行，本仓不内置任何第三方跑分。
4. **第 4 步 · 跨平台双快照 CSV 体检**：针对通达信（`GBK` / `GB18030` / `UTF-8`）、TradingView Pine Script 回放、QMT/Ptrade、Backtrader、Freqtrade 或 Pandas 导出，分别保存早截断 `T0`（`bars[:K]`）与晚截断 `T1`（`bars[:K+N]`）两份快照并比对公共历史窗：
   ```bash
   chanlun-bench audit-csv --demo --output artifacts/csv_audit_demo
   chanlun-bench audit-csv --early snapshot_t0.csv --late snapshot_t1.csv --platform auto --strict-exit
   ```
   若无 Python 环境，也可直接打开零安装纯本地浏览器检查页 [`https://chanproof.com/benchmarks/csv-check`](https://chanproof.com/benchmarks/csv-check) 拖入双 CSV 体检（数据不离本地浏览器）。
5. **第 5 步 · 核查双时间戳与候选/封板隔离**：逐条排查报告中的消失（`disappeared`）、补填（`backfilled`）、偏移（`shifted`）、字段变更（`mutated`）与因果倒置（`causal_violation`），确保候选更新绝不篡改已封板记录，且每条确认项满足 `confirm_ts >= extreme_ts`。
6. **第 6 步 · 封装可验真指纹清单**：保存输出的 `scorecard.json` 与 `blind_commit_manifest.json`（`CHANPROOF_BLIND_COMMIT_V1`），并使用 [`chanproof-verify`](https://github.com/ChanProof/chanproof-verify) 完成离线校验：
   ```bash
   pip install chanproof-verify
   chanproof-verify blind-reveal artifacts/demo_report/blind_commit_manifest.json --allow-demo-keys
   ```

---

## 关联开源仓库与学习入口

- [`ChanProof/chanlun-108-canon-notes`](https://github.com/ChanProof/chanlun-108-canon-notes) — 中英双语 L1–L6 原著边界笔记、常见误区对照与纯矢量 SVG 定理卡。
- [`ChanProof/chanlun-bench`](https://github.com/ChanProof/chanlun-bench)（`v0.2.1`，[PyPI](https://pypi.org/project/chanlun-bench/)）— 零依赖 `bars[:k+1]` 因果回放基准、40 组确定性边界样本与 `audit-csv` 双快照体检工具。
- [`ChanProof/chanproof-verify`](https://github.com/ChanProof/chanproof-verify)（[PyPI](https://pypi.org/project/chanproof-verify/)）— 零依赖离线 Ed25519 + SHA-256 公证链与 `CHANPROOF_BLIND_COMMIT_V1` 验真工具。
- [`ChanProof Learn 学习中心`](https://chanproof.com/learn?utm_source=github&utm_medium=docs&utm_campaign=awesome_chanlun&utm_content=neutral_handbook_zh) 与 [`开源引擎工程维度对比页`](https://chanproof.com/compare/chanlun-engines?utm_source=github&utm_medium=docs&utm_campaign=awesome_chanlun&utm_content=neutral_handbook_zh)。

---

*免责声明：本文档由 AI 辅助整理，旨在提供中立的开源缠论 L1–L6 几何口径与防重绘工程自检方法，不对任何第三方项目作主观优劣评价或收益评估，不构成任何投资建议（非投资建议）。*
