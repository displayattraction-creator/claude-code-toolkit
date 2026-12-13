#!/usr/bin/env python3
"""Stdlib-only static E2E test-smell detector for Playwright/Cypress/Jest/Vitest specs."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

MAX_READ_BYTES = 256 * 1024
IGNORE_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".next"}
TEST_FILE_RE = re.compile(r"(?:\.spec|\.test|\.cy|\.e2e)\.(?:[jt]sx?|mjs|cjs)$", re.IGNORECASE)

SMELL_RULES: tuple[tuple[str, str, re.Pattern[str]], ...] = (
    (
        "hardcoded_sleep",
        "Hardcoded sleep/wait; prefer auto-waiting assertions like expect(locator).toBeVisible().",
        re.compile(r"\b(?:waitForTimeout|cy\.wait)\s*\(\s*\d+|\bsetTimeout\s*\([^,]+,\s*\d{3,}"),
    ),
    (
        "focused_test_only",
        "Focused .only() test committed; remove before merging to CI.",
        re.compile(r"\b(?:test|it|describe|context)\.only\s*\("),
    ),
    (
        "absolute_url",
        "Hardcoded absolute http(s) URL in test; configure baseURL and use relative routes.",
        re.compile(r"""\b(?:goto|visit)\s*\(\s*['"]https?://"""),
    ),
    (
        "absolute_xpath",
        "Fragile absolute XPath (/html/...) selector; prefer accessible role/label/test-id locators.",
        re.compile(r"""['"](?:xpath=)?/html(?:/[a-z0-9_\[\]]+)+['"]""", re.IGNORECASE),
    ),
)


def scan_test_file(path: Path, rel_label: str) -> list[dict[str, Any]]:
    """Scan a single E2E test file for brittle smells."""
    try:
        if path.stat().st_size > MAX_READ_BYTES:
            return []
        raw = path.read_bytes()
    except OSError:
        return []
    if b"\x00" in raw:
        return []

    findings: list[dict[str, Any]] = []
    text = raw.decode("utf-8", errors="ignore")
    for line_no, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith(("//", "/*", "*")):
            continue
        for smell_id, message, rx in SMELL_RULES:
            if rx.search(line):
                findings.append({
                    "smell": smell_id,
                    "path": rel_label,
                    "line": line_no,
                    "message": message,
                })
    return findings


def scan_directory(root: Path) -> dict[str, Any]:
    """Scan JS/TS test files under *root* safely without following symlinks."""
    resolved_root = root.resolve()
    files_scanned = 0
    findings: list[dict[str, Any]] = []

    targets = [root] if root.is_file() else sorted(root.rglob("*"))
    for path in targets:
        if path.is_symlink() or not path.is_file():
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        try:
            resolved = path.resolve()
            if resolved != resolved_root and resolved_root not in resolved.parents:
                continue
        except OSError:
            continue
        if not TEST_FILE_RE.search(path.name):
            continue
        files_scanned += 1
        rel = path.name if root.is_file() else path.relative_to(root).as_posix()
        findings.extend(scan_test_file(path, rel))

    return {
        "root": root.name,
        "files_scanned": files_scanned,
        "smells_found": len(findings),
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Static E2E test-smell detector for JS/TS tests.")
    parser.add_argument("path", nargs="?", default=".", help="Test file or directory to scan")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument("--fail-on-smells", action="store_true", help="Exit 1 if any smells are found")
    args = parser.parse_args()

    target = Path(args.path).resolve()
    if not target.exists():
        print(f"ERROR: Path not found: {target}", file=sys.stderr)
        return 2

    report = scan_directory(target)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Scanned {report['files_scanned']} JS/TS test file(s); found {report['smells_found']} smell(s).")
        for item in report["findings"]:
            print(f"- [{item['smell']}] {item['path']}:{item['line']} — {item['message']}")

    if args.fail_on_smells and report["smells_found"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
