#!/usr/bin/env python3
"""Offline validator for Human-Centered UI & Design System Engineer (HCUI)."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from typing import List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = (
    "references/human-centered-ui-engineer/README.md",
    "references/human-centered-ui-engineer/gradient-policy-and-semantic-colors.md",
    "references/human-centered-ui-engineer/design-tokens-and-components.md",
    "references/human-centered-ui-engineer/shadcn-component-and-token-patterns.md",
    "references/human-centered-ui-engineer/color-science-and-icon-pipeline.md",
    "references/human-centered-ui-engineer/user-psychology-and-familiarity.md",
    "references/human-centered-ui-engineer/platform-responsive-and-accessibility.md",
    "references/human-centered-ui-engineer/design-rationale-and-review.md",
    "templates/design-system-template.md",
)
GRADIENT_RE = re.compile(r"\b(?:linear|radial|conic)-gradient\s*\(", re.IGNORECASE)
RAW_COLOR_CLASS_RE = re.compile(
    r"\b(?:bg|text|border)-(?:red|blue|green|emerald|gray|slate|zinc|neutral|indigo|purple|pink|yellow|orange|amber)-\d{2,3}\b"
)
SPACE_UTILITY_RE = re.compile(r"\bspace-[xy]-\d+\b")
POSITIVE_TABINDEX_RE = re.compile(r"\btabIndex\s*=\s*\{?\s*[1-9]\d*\s*\}?")
EMOJI_UI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]")
UI_EXTENSIONS = {".css", ".scss", ".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
NO_EMOJI_EXTENSIONS = UI_EXTENSIONS | {".dart", ".kt", ".swift"}
IGNORED_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}


def _iter_ui_files(target_root: Path, extensions: set[str]):
    resolved = target_root.resolve()
    for dirpath, dirnames, filenames in os.walk(resolved, followlinks=False):
        dirnames[:] = [
            d for d in sorted(dirnames)
            if d not in IGNORED_DIRS and not (Path(dirpath) / d).is_symlink()
        ]
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if fpath.is_symlink() or fpath.suffix.lower() not in extensions:
                continue
            yield resolved, fpath


def validate_hcui(repo_root: Path = REPO_ROOT) -> List[str]:
    errors: List[str] = []
    for rel in REQUIRED_FILES:
        if not (repo_root / rel).is_file():
            errors.append(f"Missing HCUI file: {rel}")
    return errors


def scan_gradients(target_root: Path) -> List[Tuple[str, int]]:
    """Flag CSS/UI gradient occurrences for design-system review (read-only, symlink-safe)."""
    findings: List[Tuple[str, int]] = []
    for resolved, fpath in _iter_ui_files(target_root, UI_EXTENSIONS):
        text = fpath.read_text(encoding="utf-8", errors="ignore")
        matches = len(GRADIENT_RE.findall(text))
        if matches:
            findings.append((fpath.relative_to(resolved).as_posix(), matches))
    return findings


def scan_token_and_a11y_antipatterns(target_root: Path) -> List[Tuple[str, str, int]]:
    """Flag raw Tailwind palette colors, space-x/y utilities, and positive tabIndex in UI code."""
    findings: List[Tuple[str, str, int]] = []
    checks = (
        ("raw_palette_color", RAW_COLOR_CLASS_RE),
        ("space_utility", SPACE_UTILITY_RE),
        ("positive_tabindex", POSITIVE_TABINDEX_RE),
    )
    for resolved, fpath in _iter_ui_files(target_root, UI_EXTENSIONS):
        text = fpath.read_text(encoding="utf-8", errors="ignore")
        rel = fpath.relative_to(resolved).as_posix()
        for check_name, pattern in checks:
            count = len(pattern.findall(text))
            if count:
                findings.append((rel, check_name, count))
    return findings


def scan_no_emoji_ui(target_root: Path) -> List[Tuple[str, int]]:
    """Flag emoji pictographs inside UI code while preserving multilingual text."""
    findings: List[Tuple[str, int]] = []
    for resolved, fpath in _iter_ui_files(target_root, NO_EMOJI_EXTENSIONS):
        text = fpath.read_text(encoding="utf-8", errors="ignore")
        matches = len(EMOJI_UI_RE.findall(text))
        if matches:
            findings.append((fpath.relative_to(resolved).as_posix(), matches))
    return findings


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate HCUI integration or flag UI gradients/token issues (offline).")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root directory.")
    parser.add_argument("--scan-gradients", type=Path, default=None, help="Optional UI directory to flag gradients.")
    parser.add_argument("--scan-tokens", type=Path, default=None, help="Optional UI directory to flag raw palette colors, space-x/y, and positive tabIndex.")
    parser.add_argument("--scan-no-emoji", type=Path, default=None, help="Optional UI directory to flag prohibited emoji pictographs in UI code.")
    args = parser.parse_args(argv)

    if args.scan_gradients is not None:
        flagged = scan_gradients(args.scan_gradients)
        print(f"Gradient review scan: {len(flagged)} file(s) with gradients.")
        for rel, count in flagged:
            print(f"- [REVIEW] {rel}: {count} gradient(s)")
        return 0

    if args.scan_tokens is not None:
        token_findings = scan_token_and_a11y_antipatterns(args.scan_tokens)
        print(f"Token & A11y scan: {len(token_findings)} finding(s).")
        for rel, kind, count in token_findings:
            print(f"- [REVIEW] {rel}: {kind} ({count})")
        return 0

    if args.scan_no_emoji is not None:
        emoji_findings = scan_no_emoji_ui(args.scan_no_emoji)
        print(f"No-Emoji UI scan: {len(emoji_findings)} file(s) with emoji pictographs.")
        for rel, count in emoji_findings:
            print(f"- [FAIL] {rel}: {count} emoji pictograph(s)")
        return 1 if emoji_findings else 0

    errors = validate_hcui(args.root)
    if errors:
        for err in errors:
            print(f"Validation error: {err}", file=sys.stderr)
        return 1
    print("Valid HCUI integration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
