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
UI_EXTENSIONS = {".css", ".scss", ".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
IGNORED_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}


def validate_hcui(repo_root: Path = REPO_ROOT) -> List[str]:
    errors: List[str] = []
    for rel in REQUIRED_FILES:
        if not (repo_root / rel).is_file():
            errors.append(f"Missing HCUI file: {rel}")
    return errors


def scan_gradients(target_root: Path) -> List[Tuple[str, int]]:
    """Flag CSS/UI gradient occurrences for design-system review (read-only, symlink-safe)."""
    resolved = target_root.resolve()
    findings: List[Tuple[str, int]] = []
    for dirpath, dirnames, filenames in os.walk(resolved, followlinks=False):
        dirnames[:] = [
            d for d in sorted(dirnames)
            if d not in IGNORED_DIRS and not (Path(dirpath) / d).is_symlink()
        ]
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if fpath.is_symlink() or fpath.suffix.lower() not in UI_EXTENSIONS:
                continue
            text = fpath.read_text(encoding="utf-8", errors="ignore")
            matches = len(GRADIENT_RE.findall(text))
            if matches:
                findings.append((fpath.relative_to(resolved).as_posix(), matches))
    return findings


def scan_token_and_a11y_antipatterns(target_root: Path) -> List[Tuple[str, str, int]]:
    """Flag raw Tailwind palette colors, space-x/y utilities, and positive tabIndex in UI code."""
    resolved = target_root.resolve()
    findings: List[Tuple[str, str, int]] = []
    checks = (
        ("raw_palette_color", RAW_COLOR_CLASS_RE),
        ("space_utility", SPACE_UTILITY_RE),
        ("positive_tabindex", POSITIVE_TABINDEX_RE),
    )
    for dirpath, dirnames, filenames in os.walk(resolved, followlinks=False):
        dirnames[:] = [
            d for d in sorted(dirnames)
            if d not in IGNORED_DIRS and not (Path(dirpath) / d).is_symlink()
        ]
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if fpath.is_symlink() or fpath.suffix.lower() not in UI_EXTENSIONS:
                continue
            text = fpath.read_text(encoding="utf-8", errors="ignore")
            rel = fpath.relative_to(resolved).as_posix()
            for check_name, pattern in checks:
                count = len(pattern.findall(text))
                if count:
                    findings.append((rel, check_name, count))
    return findings


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate HCUI integration or flag UI gradients/token issues (offline).")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root directory.")
    parser.add_argument("--scan-gradients", type=Path, default=None, help="Optional UI directory to flag gradients.")
    parser.add_argument("--scan-tokens", type=Path, default=None, help="Optional UI directory to flag raw palette colors, space-x/y, and positive tabIndex.")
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

    errors = validate_hcui(args.root)
    if errors:
        for err in errors:
            print(f"Validation error: {err}", file=sys.stderr)
        return 1
    print("Valid HCUI integration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
