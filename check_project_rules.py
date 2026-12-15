#!/usr/bin/env python3
"""Lightweight Markdown project checks for book repositories."""

from __future__ import annotations

import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parent
SKIP_DIRS = {
    ".agent",
    ".agents",
    ".git",
    ".mdpress",
    "_book",
    "_site",
    "dist",
    "node_modules",
}
LINK_RE = re.compile(r"(!?)\[[^\]]*\]\(([^)\s]+(?:\s+\"[^\"]*\")?)\)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
VOLATILE_META_RE = re.compile(
    r"<!--\s*volatile-meta:\s*verified_at=(\d{4}-\d{2}-\d{2})\s+"
    r"expires_at=(\d{4}-\d{2}-\d{2})\s+ttl_days=(\d+)\s*-->"
)
VOLATILE_STATUS_RE = re.compile(r"<!--\s*volatile-status:\s*(.*?)\s*-->")
VOLATILE_ATTR_RE = re.compile(r"([a-z_]+)=([^\s]+)")
RETIRED_GPT_55_RE = re.compile(r"\bGPT(?:-|\s)5\.5\b", re.IGNORECASE)
EXPLICIT_LEGACY_CONTEXT_RE = re.compile(
    r"历史|迁移|兼容|旧版|旧型号|存量|此前|上一代|原有|遗留|退役"
)
ACTIVE_MODEL_GUIDANCE_RE = re.compile(
    r"当前(?:默认|前沿|旗舰)|默认(?:候选|模型|使用)|优先(?:评估|选择|使用)|"
    r"首选|推荐(?:用于|使用|选择)?|升级到|高复杂度任务"
)
EN_LEGACY_CONTEXT_RE = re.compile(
    r"\b(?:historical model|legacy migration|migration baselines?)\b", re.IGNORECASE
)
EN_ACTIVE_GUIDANCE_RE = re.compile(
    r"\b(?:default|recommend\w*|prefer\w*|use|choose|upgrade to|first choice)\b", re.IGNORECASE
)
VERIFICATION_DATE_RES = (
    re.compile(r"(?:核验日期|验证日期)\s*[：:=]\s*(\d{4}-\d{2}-\d{2})"),
    re.compile(r"\bverified_at=(\d{4}-\d{2}-\d{2})\b"),
    re.compile(r"按\s*(\d{4}-\d{2}-\d{2})\s*官方文档"),
)
RESTORED_ACCESS_DATE_RE = re.compile(
    r"(\d{4}-\d{2}-\d{2})[^。\n]{0,40}(?:恢复(?:了)?访问|访问(?:已经|已)?恢复)"
)
PRODUCTION_STAGE_RE = re.compile(
    r"<!--\s*production-stage:\s*order=(\d+)\s+id=([^\s]+)\s+"
    r"link=([^\s]+)\s+artifact=([^\s]+)\s*-->"
)
PRODUCTION_STAGE_ORDER = (
    "prompt-contract",
    "eval",
    "context",
    "deterministic-workflow",
    "single-agent",
    "multi-agent",
)
REQUIRED_VOLATILE_FACT_IDS = {
    "openai-gpt-5.6",
    "anthropic-sonnet-5",
    "anthropic-fable-access",
    "anthropic-sonnet-pricing",
    "google-gemini-models",
}
VOLATILE_MIRRORS = {
    "openai-gpt-5.6": {
        "02_llm_basics/2.2_major_models.md": ("GPT-5.6", "GPT-6 Astra"),
        "10_multimodal/10.1_multimodal_overview.md": ("GPT-5.6", "GPT-6"),
        "10_multimodal/10.3_audio_video.md": ("GPT-5.6",),
        "10_multimodal/10.5_multimodal_prompting_advanced.md": ("GPT-5.6", "GPT-6"),
        "10_multimodal/summary.md": ("GPT-5.6", "GPT-6"),
        "13_platform_specific/13.1_openai_gpt.md": (
            "gpt-6-astra",
            "gpt-6.1-terra",
            "gpt-5.6-sol",
            "gpt-5.6-terra",
            "gpt-5.6-luna",
            "Responses API",
        ),
        "13_platform_specific/summary.md": ("GPT-5.6",),
        "14_future/14.2_multi_agent.md": ("GPT-5.6", "beta"),
    },
    "anthropic-sonnet-5": {
        "02_llm_basics/2.2_major_models.md": ("Claude Sonnet 5.5", "Claude Opus 5.5"),
        "06_chain_of_thought/6.5_reasoning_models.md": ("Claude Sonnet 5.5",),
        "09_rag/9.4_advanced_rag.md": ("Claude Opus 5.5",),
        "10_multimodal/10.1_multimodal_overview.md": ("Claude Opus 5.5", "Claude Sonnet 5.5"),
        "10_multimodal/10.3_audio_video.md": ("Claude Opus 5.5",),
        "10_multimodal/10.5_multimodal_prompting_advanced.md": ("Claude Opus 5.5",),
        "10_multimodal/summary.md": ("Claude Opus 5.5",),
        "13_platform_specific/13.2_anthropic_claude.md": ("Claude Sonnet 5.5", "Claude Opus 5.5"),
        "13_platform_specific/summary.md": ("Claude Sonnet 5.5",),
    },
    "anthropic-fable-access": {
        "02_llm_basics/2.2_major_models.md": ("2026-07-01", "恢复"),
        "13_platform_specific/13.2_anthropic_claude.md": ("2026-07-01", "恢复"),
        "13_platform_specific/summary.md": ("2026-07-01", "恢复"),
    },
    "google-gemini-models": {
        "02_llm_basics/2.2_major_models.md": ("Gemini 3.5 Flash", "Gemini 3.1 Pro Preview"),
        "09_rag/9.4_advanced_rag.md": ("Gemini 3.6 Flash",),
        "10_multimodal/10.1_multimodal_overview.md": ("Gemini 3.8 Flash", "Gemini 3.1 Pro Preview"),
        "10_multimodal/10.3_audio_video.md": ("Gemini 3.8 Flash",),
        "10_multimodal/10.5_multimodal_prompting_advanced.md": ("Gemini 3.8 Flash",),
        "10_multimodal/summary.md": ("Gemini 3.8 Flash",),
        "13_platform_specific/13.3_google_gemini.md": ("Stable", "Preview"),
        "13_platform_specific/summary.md": ("Stable", "Preview"),
    },
}


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        files.append(path)
    return sorted(files)


def strip_fenced_blocks(text: str) -> str:
    output: list[str] = []
    in_fence = False
    fence_marker = ""
    fence_len = 0
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            char = marker[0]
            length = len(marker)
            if not in_fence:
                in_fence = True
                fence_marker = char
                fence_len = length
            elif char == fence_marker and length >= fence_len:
                in_fence = False
            output.append("")
            continue
        output.append("" if in_fence else line)
    return "\n".join(output)


def check_fences(path: Path, text: str) -> list[str]:
    issues: list[str] = []
    stack: list[tuple[str, int, int]] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        match = FENCE_RE.match(line)
        if not match:
            continue
        marker = match.group(1)
        char = marker[0]
        length = len(marker)
        if not stack:
            stack.append((char, length, line_no))
            continue
        open_char, open_len, _ = stack[-1]
        if char == open_char and length >= open_len:
            stack.pop()
        else:
            stack.append((char, length, line_no))
    for _, _, line_no in stack:
        issues.append(f"{path.relative_to(ROOT)}:{line_no}: unclosed fenced code block")
    return issues


def is_local_target(target: str) -> bool:
    parsed = urlparse(target)
    return not parsed.scheme and not parsed.netloc and not target.startswith("#")


def normalize_target(raw_target: str) -> str:
    target = raw_target.strip()
    if " " in target and target.count('"') >= 2:
        target = target.split(" ", 1)[0]
    return unquote(target.split("#", 1)[0])


def check_links(path: Path, text: str) -> list[str]:
    issues: list[str] = []
    body = strip_fenced_blocks(text)
    for match in LINK_RE.finditer(body):
        raw_target = match.group(2).strip()
        target = normalize_target(raw_target)
        if not target or not is_local_target(raw_target):
            continue
        target_path = (path.parent / target).resolve()
        try:
            target_path.relative_to(ROOT)
        except ValueError:
            continue
        if not target_path.exists():
            line_no = body[: match.start()].count("\n") + 1
            issues.append(
                f"{path.relative_to(ROOT)}:{line_no}: missing local link target: {raw_target}"
            )
    return issues


def check_summary_links() -> list[str]:
    summary = ROOT / "SUMMARY.md"
    if not summary.exists():
        return []
    return check_links(summary, summary.read_text(encoding="utf-8", errors="ignore"))


def _parse_iso(value: str, field: str, issues: list[str]) -> date | None:
    try:
        return date.fromisoformat(value)
    except ValueError:
        issues.append(f"appendix/h_volatile_facts.md: invalid {field}={value!r}")
        return None


def check_volatile_facts(
    root: Path = ROOT,
    as_of: date | None = None,
    required_fact_ids: set[str] | None = None,
) -> list[str]:
    """Validate the dated volatile-fact ledger and its state transitions."""

    ledger = root / "appendix/h_volatile_facts.md"
    if not ledger.exists():
        return ["appendix/h_volatile_facts.md: missing volatile-fact ledger"]
    text = ledger.read_text(encoding="utf-8", errors="ignore")
    issues: list[str] = []
    meta = VOLATILE_META_RE.search(text)
    if not meta:
        return ["appendix/h_volatile_facts.md: missing volatile-meta contract"]
    verified = _parse_iso(meta.group(1), "verified_at", issues)
    expires = _parse_iso(meta.group(2), "expires_at", issues)
    ttl_days = int(meta.group(3))
    if ttl_days != 30:
        issues.append("appendix/h_volatile_facts.md: ttl_days must equal 30")
    if verified and expires and expires != verified + timedelta(days=ttl_days):
        issues.append("appendix/h_volatile_facts.md: expires_at must equal verified_at + ttl_days")
    today = as_of or date.today()
    if verified and verified > today:
        issues.append(
            "appendix/h_volatile_facts.md: "
            f"verified_at is in the future ({verified.isoformat()})"
        )
    if expires and today > expires:
        issues.append(f"appendix/h_volatile_facts.md: volatile facts expired on {expires.isoformat()}")

    observed: set[str] = set()
    for match in VOLATILE_STATUS_RE.finditer(text):
        attrs = dict(VOLATILE_ATTR_RE.findall(match.group(1)))
        fact_id = attrs.get("id", "<missing-id>")
        status = attrs.get("status", "<missing-status>")
        if fact_id in observed:
            issues.append(f"appendix/h_volatile_facts.md: duplicate volatile fact id {fact_id}")
        observed.add(fact_id)
        if status not in {"current", "future", "conflict", "resolved-conflict"}:
            issues.append(f"appendix/h_volatile_facts.md: {fact_id} has unknown status {status}")
            continue
        if status == "future":
            effective = attrs.get("effective_at")
            if not effective:
                issues.append(f"appendix/h_volatile_facts.md: {fact_id} future status requires effective_at")
            else:
                parsed = _parse_iso(effective, f"{fact_id}.effective_at", issues)
                if parsed and verified and parsed <= verified:
                    issues.append(f"appendix/h_volatile_facts.md: {fact_id} effective_at must be after verified_at")
                if parsed and today >= parsed:
                    issues.append(
                        "appendix/h_volatile_facts.md: "
                        f"{fact_id} status=future reached effective_at={effective}; "
                        "transition to the current official status"
                    )
        elif status == "conflict":
            next_review = attrs.get("next_review_at")
            if not next_review:
                issues.append(f"appendix/h_volatile_facts.md: {fact_id} conflict status requires next_review_at")
            else:
                parsed = _parse_iso(next_review, f"{fact_id}.next_review_at", issues)
                if parsed and verified and parsed < verified:
                    issues.append(
                        "appendix/h_volatile_facts.md: "
                        f"{fact_id} status=conflict next_review_at must be on or after verified_at"
                    )
                if parsed and today > parsed:
                    issues.append(
                        "appendix/h_volatile_facts.md: "
                        f"{fact_id} status=conflict review is overdue "
                        f"(next_review_at={next_review})"
                    )
        elif status == "resolved-conflict":
            if attrs.get("previous") != "conflict":
                issues.append(f"appendix/h_volatile_facts.md: {fact_id} requires previous=conflict")
            resolved = attrs.get("resolved_at")
            if not resolved:
                issues.append(f"appendix/h_volatile_facts.md: {fact_id} resolved status requires resolved_at")
            else:
                parsed = _parse_iso(resolved, f"{fact_id}.resolved_at", issues)
                if parsed and verified and parsed > verified:
                    issues.append(
                        "appendix/h_volatile_facts.md: "
                        f"{fact_id} status=resolved-conflict resolved_at must be on or before verified_at"
                    )
                if parsed and parsed > today:
                    issues.append(
                        "appendix/h_volatile_facts.md: "
                        f"{fact_id} status=resolved-conflict resolved_at must be on or before as_of"
                    )

    required = REQUIRED_VOLATILE_FACT_IDS if required_fact_ids is None else required_fact_ids
    for missing in sorted(required - observed):
        issues.append(f"appendix/h_volatile_facts.md: missing volatile fact id {missing}")
    return issues


def check_volatile_mirrors(root: Path = ROOT) -> list[str]:
    """Ensure repeated model/platform/future guidance references the ledger."""

    issues: list[str] = []
    for fact_id, files in VOLATILE_MIRRORS.items():
        marker = f"<!-- volatile-ref: {fact_id} -->"
        for relative, required_tokens in files.items():
            path = root / relative
            if not path.exists():
                issues.append(f"{relative}: missing volatile mirror")
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            if marker not in text:
                issues.append(f"{relative}: missing {marker}")
            for token in required_tokens:
                if token not in text:
                    issues.append(f"{relative}: volatile mirror {fact_id} missing {token!r}")
            if fact_id == "anthropic-fable-access" and "2026-06-12 起访问暂停" in text:
                issues.append(f"{relative}: stale Fable access suspension remains active")
    return issues


def check_retired_model_recommendations(root: Path = ROOT) -> list[str]:
    """Allow GPT-5.5 only when the same line explicitly marks legacy context."""

    issues: list[str] = []
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), 1):
            if not RETIRED_GPT_55_RE.search(line):
                continue
            legacy = EXPLICIT_LEGACY_CONTEXT_RE.search(line)
            active = ACTIVE_MODEL_GUIDANCE_RE.search(line)
            if path.relative_to(root).parts[0] == "en":
                legacy = legacy or EN_LEGACY_CONTEXT_RE.search(line)
                active = active or EN_ACTIVE_GUIDANCE_RE.search(line)
            if legacy and not active:
                continue
            issues.append(
                f"{path.relative_to(root)}:{line_no}: ambiguous GPT-5.5 active guidance: "
                f"{line.strip()}"
            )
    return issues


def check_verification_chronology(root: Path = ROOT) -> list[str]:
    """Reject a verification label older than a restored-access fact it asserts."""

    issues: list[str] = []
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        restored_dates: list[date] = []
        for match in RESTORED_ACCESS_DATE_RE.finditer(text):
            raw = match.group(1)
            try:
                restored_dates.append(date.fromisoformat(raw))
            except ValueError:
                line_no = text[: match.start()].count("\n") + 1
                issues.append(
                    f"{path.relative_to(root)}:{line_no}: invalid restored-access date {raw}"
                )
        if not restored_dates:
            continue
        latest_restoration = max(restored_dates)
        for pattern in VERIFICATION_DATE_RES:
            for match in pattern.finditer(text):
                raw = match.group(1)
                try:
                    verified = date.fromisoformat(raw)
                except ValueError:
                    line_no = text[: match.start()].count("\n") + 1
                    issues.append(
                        f"{path.relative_to(root)}:{line_no}: invalid verification date {raw}"
                    )
                    continue
                if verified >= latest_restoration:
                    continue
                line_no = text[: match.start()].count("\n") + 1
                issues.append(
                    f"{path.relative_to(root)}:{line_no}: verification date "
                    f"{verified.isoformat()} predates restored-access fact "
                    f"{latest_restoration.isoformat()}"
                )
    return issues


def check_production_spine(root: Path = ROOT) -> list[str]:
    """Validate the ordered production path without renumbering the book."""

    relative = Path("appendix/i_production_spine.md")
    path = root / relative
    if not path.exists():
        return [f"{relative}: missing production spine"]
    text = path.read_text(encoding="utf-8", errors="ignore")
    rows = PRODUCTION_STAGE_RE.findall(text)
    issues: list[str] = []
    if len(rows) != len(PRODUCTION_STAGE_ORDER):
        issues.append(f"{relative}: expected {len(PRODUCTION_STAGE_ORDER)} production stages")
        return issues
    for expected_order, expected_id in enumerate(PRODUCTION_STAGE_ORDER, 1):
        order_raw, stage_id, link, artifact = rows[expected_order - 1]
        if int(order_raw) != expected_order or stage_id != expected_id:
            issues.append(
                f"{relative}: stage {expected_order} must be {expected_id}, got {stage_id}"
            )
        target = (path.parent / link).resolve()
        try:
            target.relative_to(root.resolve())
        except ValueError:
            issues.append(f"{relative}: stage {stage_id} link escapes repository")
        else:
            if not target.is_file():
                issues.append(f"{relative}: stage {stage_id} missing link target {link}")
        if not artifact or artifact in {"none", "TBD", "TODO"}:
            issues.append(f"{relative}: stage {stage_id} lacks an acceptance artifact")
    return issues


def main() -> int:
    issues: list[str] = []
    files = iter_markdown_files()
    for path in files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        issues.extend(check_fences(path, text))
        issues.extend(check_links(path, text))
    issues.extend(check_summary_links())
    issues.extend(check_volatile_facts())
    issues.extend(check_volatile_mirrors())
    issues.extend(check_retired_model_recommendations())
    issues.extend(check_verification_chronology())
    issues.extend(check_production_spine())

    if issues:
        print("\n".join(sorted(set(issues))))
        print(f"\n{len(set(issues))} issue(s) found across {len(files)} Markdown files.")
        return 1
    print(f"All {len(files)} Markdown files passed project checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
