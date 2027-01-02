"""Deterministic hygiene & neutrality verification suite for WO57 awesome-chanlun handbooks.

Zero bare `assert` statements so behavior is identical under normal and `python -O` execution.
"""
from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parent.parent
EN_HANDBOOK = REPO_ROOT / "docs" / "NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md"
ZH_HANDBOOK = REPO_ROOT / "docs" / "中立开源缠论L1_L6口径与防重绘对照手册_ZH.md"
README_EN = REPO_ROOT / "README.md"
README_ZH = REPO_ROOT / "README.zh-CN.md"
BASELINE_JSON = REPO_ROOT / "provenance" / "baseline.json"
LICENSE_FILE = REPO_ROOT / "LICENSE"

_MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)\s]*)?\)")
_FABRICATED_SCORE_RE = re.compile(
    r"(?:czsc|chan\.py|chanlun-pro|chanlun\.py|chanlun-02)[^\n]{0,40}?\b\d+(?:\.\d+)?%",
    re.IGNORECASE,
)
_HOSTILE_TERMS = (
    "垃圾",
    "垃圾代码",
    "造假作者",
    "骗子库",
    "抄袭",
    "garbage library",
    "scam repo",
    "broken author",
    "worst engine",
    "fake repo",
)
_L7_L9_FORBIDDEN_RE = re.compile(
    r"(?<![A-Za-z0-9_])(?:B1|B2|B3|S1|S2|S3|b1_price|b2_price|b3_price|stop_anchor|auto_buy_signal)(?![A-Za-z0-9_])"
    r"|一买|二买|三买|一卖|二卖|三卖|止损价|实盘带单|稳赚不赔|胜率高达",
    re.IGNORECASE,
)
_INTERNAL_JARGON = (
    "纯合成教学示例",
    "待人工复核",
    "锁定箱体偏移 0.00",
    "锁框偏移 0.00",
    "本地索引",
    "合成算例",
    "ABOVE_ZG",
    "HOLD_WAIT_L7_SEAL",
    "25.md",
    "SocialMedia-OS",
    "ChanProof-Media-Factory",
    "VM2_Delivery",
    "D:\\",
    "C:\\",
)


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _read_utf8_no_bom(path: Path) -> str:
    _require(path.is_file(), f"Missing required file: {path}")
    raw = path.read_bytes()
    _require(not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM forbidden in {path.name}")
    return raw.decode("utf-8")


def _strip_fenced_blocks(text: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def _check_table_separators(text: str, name: str) -> None:
    in_fence = False
    for line_no, raw in enumerate(text.splitlines(), start=1):
        s = raw.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or "|" not in s:
            continue
        cells = s.split("|")
        if s.startswith("|"):
            cells = cells[1:]
        if s.endswith("|") and cells:
            cells = cells[:-1]
        if cells and all(re.match(r"^\s*:?-+:?\s*$", c) for c in cells):
            for c in cells:
                _require(
                    c.count("-") >= 3,
                    f"{name}:L{line_no} separator cell {c.strip()!r} has < 3 hyphens",
                )


def _check_code_fences_balanced(text: str, name: str) -> None:
    fence_count = sum(1 for line in text.splitlines() if line.lstrip().startswith("```"))
    _require(fence_count % 2 == 0, f"{name} has unbalanced code fences: {fence_count}")


def _check_relative_links(md_path: Path, text: str) -> None:
    prose = _strip_fenced_blocks(text)
    for match in _MD_LINK_RE.finditer(prose):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (md_path.parent / target).resolve()
        _require(
            resolved.exists(),
            f"{md_path.name} broken relative link: {target!r} -> {resolved}",
        )


def test_required_files_and_encoding() -> None:
    for path in (EN_HANDBOOK, ZH_HANDBOOK, README_EN, README_ZH):
        content = _read_utf8_no_bom(path)
        _require(len(content.strip()) >= 800, f"{path.name} content unexpectedly short: {len(content)}")
        _check_code_fences_balanced(content, path.name)
        _check_table_separators(content, path.name)
        _check_relative_links(path, content)


def test_five_divergence_axes_and_six_step_checklist_present() -> None:
    en = _read_utf8_no_bom(EN_HANDBOOK)
    en_required = (
        "### 1. L1",
        "### 2. L2",
        "### 3. L3",
        "### 4. L4 / L5",
        "### 5. L6",
        "Step 1",
        "Step 2",
        "Step 3",
        "Step 4",
        "Step 5",
        "Step 6",
        "chanlun-bench",
        "chanlun-108-canon-notes",
        "chanproof-verify",
        "0.2.1",
        "audit-csv",
        "bars[:k+1]",
        "3 + 1 + 3",
        "ZD = max(lows), ZG = min(highs)",
        "CLB-001",
        "CLB-040",
        "LIVE_TRADING_APPROVED = NO",
        "AI-assisted",
        "not financial advice",
    )
    en_lower = en.lower()
    for token in en_required:
        _require(token.lower() in en_lower, f"EN handbook missing required anchor: {token!r}")

    zh = _read_utf8_no_bom(ZH_HANDBOOK)
    zh_required = (
        "### 1. L1",
        "### 2. L2",
        "### 3. L3",
        "### 4. L4 / L5",
        "### 5. L6",
        "第 1 步",
        "第 2 步",
        "第 3 步",
        "第 4 步",
        "第 5 步",
        "第 6 步",
        "chanlun-bench",
        "chanlun-108-canon-notes",
        "chanproof-verify",
        "0.2.1",
        "audit-csv",
        "bars[:k+1]",
        "独立过渡合并柱",
        "3+1+3",
        "ZD = max(低), ZG = min(高)",
        "老笔",
        "新笔",
        "特征序列缺口",
        "MACD",
        "LIVE_TRADING_APPROVED = NO",
        "AI 辅助",
        "不构成任何投资建议",
    )
    for token in zh_required:
        _require(token in zh, f"ZH handbook missing required anchor: {token!r}")


def test_readme_indexes_both_handbooks() -> None:
    en_readme = _read_utf8_no_bom(README_EN)
    zh_readme = _read_utf8_no_bom(README_ZH)
    _require("NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md" in en_readme, "README.md missing EN handbook link")
    _require("中立开源缠论L1_L6口径与防重绘对照手册_ZH.md" in en_readme, "README.md missing ZH handbook link")
    _require("README.zh-CN.md" in en_readme, "README.md missing README.zh-CN.md link")
    _require("NEUTRAL_L1_L6_BENCHMARK_HANDBOOK_EN.md" in zh_readme, "README.zh-CN.md missing EN handbook link")
    _require("中立开源缠论L1_L6口径与防重绘对照手册_ZH.md" in zh_readme, "README.zh-CN.md missing ZH handbook link")
    _require("README.md" in zh_readme, "README.zh-CN.md missing README.md backlink")


def test_neutrality_no_fabricated_scores_no_jargon_no_l7_l9() -> None:
    for path in (EN_HANDBOOK, ZH_HANDBOOK, README_EN, README_ZH):
        content = _read_utf8_no_bom(path)
        prose = _strip_fenced_blocks(content)
        score_hit = _FABRICATED_SCORE_RE.search(prose)
        _require(
            score_hit is None,
            f"{path.name} contains potential fabricated third-party numeric score: {score_hit.group(0) if score_hit else ''}",
        )
        lower_prose = prose.lower()
        for bad in _HOSTILE_TERMS:
            _require(bad.lower() not in lower_prose, f"{path.name} contains non-neutral term: {bad!r}")
        l7_hit = _L7_L9_FORBIDDEN_RE.search(prose)
        _require(
            l7_hit is None,
            f"{path.name} contains out-of-scope L7-L9 term: {l7_hit.group(0) if l7_hit else ''}",
        )
        for jargon in _INTERNAL_JARGON:
            _require(jargon not in content, f"{path.name} leaks internal jargon/path: {jargon!r}")


def test_causal_timestamp_inequality_semantics() -> None:
    forbidden_ineq = ("confirm_k < birth_k", "confirm_k<birth_k")
    for path in (EN_HANDBOOK, ZH_HANDBOOK, README_EN, README_ZH):
        content = _read_utf8_no_bom(path)
        for bad in forbidden_ineq:
            _require(bad not in content, f"{path.name} contains inverted causal inequality: {bad!r}")

    required_tokens = (
        "extreme_k < confirm_k",
        "birth_k = confirm_k <= k",
        "record_ts < confirm_ts",
        "birth_k > k",
        "confirm_ts < ts",
        "causal_order_violation",
        "backfilled",
        "confirm_ts >= extreme_ts",
    )
    for path in (EN_HANDBOOK, ZH_HANDBOOK):
        content = _read_utf8_no_bom(path)
        for tok in required_tokens:
            _require(tok in content, f"{path.name} missing required causal inequality token: {tok!r}")


def test_license_matches_provenance_baseline() -> None:
    baseline = json.loads(_read_utf8_no_bom(BASELINE_JSON))
    expected_sha = baseline["license_sha256"].lower()
    actual_sha = hashlib.sha256(LICENSE_FILE.read_bytes()).hexdigest().lower()
    _require(
        actual_sha == expected_sha,
        f"LICENSE SHA-256 drifted from provenance baseline: expected={expected_sha}, actual={actual_sha}",
    )


def test_this_suite_has_zero_bare_asserts() -> None:
    tree = ast.parse(_read_utf8_no_bom(Path(__file__)), filename=__file__)
    assert_nodes = [node for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    _require(not assert_nodes, f"Found {len(assert_nodes)} bare assert statement(s) in {__file__}")
