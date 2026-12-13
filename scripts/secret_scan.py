#!/usr/bin/env python3
"""Stdlib-only redacted secret scanner and HAR header sanitizer."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterator

MAX_READ_BYTES = 256 * 1024

IGNORE_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".cache",
    ".next",
    "target",
}

SENSITIVE_HEADERS = {
    "authorization",
    "cookie",
    "set-cookie",
    "x-api-key",
    "x-auth-token",
    "anthropic-auth-token",
    "proxy-authorization",
}

# Ordered most-specific first; matches are ALWAYS redacted before output.
PATTERNS: list[tuple[str, str, str, str]] = [
    ("AWS_ACCESS_KEY", "critical", "aws", r"\b(AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("AWS_SECRET_TYPED", "critical", "aws", r"(?i)aws[_\-]?secret[_\-]?access[_\-]?key['\"\s:=]+([A-Za-z0-9/+=]{40})"),
    ("GCP_SERVICE_ACCOUNT", "critical", "gcp", r'"type"\s*:\s*"service_account"'),
    ("GOOGLE_API_KEY", "high", "gcp", r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    ("GH_PAT_CLASSIC", "critical", "github", r"\bghp_[A-Za-z0-9]{36}\b"),
    ("GH_PAT_FINEGRAINED", "critical", "github", r"\bgithub_pat_[A-Za-z0-9_]{82}\b"),
    ("GH_OAUTH", "high", "github", r"\bgho_[A-Za-z0-9]{36}\b"),
    ("GH_S2S", "high", "github", r"\bgh[usr]_[A-Za-z0-9]{36,}\b"),
    ("STRIPE_LIVE", "critical", "stripe", r"\bsk_live_[0-9A-Za-z]{24,}\b"),
    ("STRIPE_TEST", "low", "stripe", r"\bsk_test_[0-9A-Za-z]{24,}\b"),
    ("SLACK_TOKEN", "high", "slack", r"\bxox[abpors]-[0-9A-Za-z\-]{10,48}\b"),
    ("SLACK_WEBHOOK", "medium", "slack", r"https://hooks\.slack\.com/services/T[A-Z0-9]+/B[A-Z0-9]+/[A-Za-z0-9]+"),
    ("SENDGRID", "high", "email_svc", r"\bSG\.[A-Za-z0-9_\-]{22}\.[A-Za-z0-9_\-]{43}\b"),
    ("MAILGUN_V1", "high", "email_svc", r"\bkey-[0-9a-zA-Z]{32}\b"),
    ("TWILIO_API", "high", "twilio", r"\bSK[0-9a-fA-F]{32}\b"),
    ("JWT", "medium", "jwt", r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\b"),
    ("BEARER_AUTH", "medium", "bearer", r"(?i)authorization[\"'=: ]+bearer\s+[A-Za-z0-9._\-]{20,}"),
    ("BASIC_AUTH_URL", "medium", "basic_auth", r"https?://[^/\s:@]+:[^/\s:@]+@[^/\s]+"),
    ("RSA_PRIVKEY", "critical", "private_key", r"-----BEGIN RSA PRIVATE KEY-----"),
    ("EC_PRIVKEY", "critical", "private_key", r"-----BEGIN EC PRIVATE KEY-----"),
    ("OPENSSH_PRIVKEY", "critical", "private_key", r"-----BEGIN OPENSSH PRIVATE KEY-----"),
    ("GENERIC_PRIVKEY", "critical", "private_key", r"-----BEGIN (?:DSA |PGP |)PRIVATE KEY-----"),
    ("ANTHROPIC_API", "critical", "ai_api", r"\bsk-ant-(?:api03|admin01)-[A-Za-z0-9_\-]{93,}\b"),
    ("OPENAI_LEGACY", "critical", "ai_api", r"\bsk-[A-Za-z0-9]{20}T3BlbkFJ[A-Za-z0-9]{20}\b"),
    ("OPENAI_PROJECT", "critical", "ai_api", r"\bsk-proj-[A-Za-z0-9_\-]{40,}T3BlbkFJ[A-Za-z0-9_\-]{40,}\b"),
    ("NVIDIA_NIM_KEY", "high", "ai_api", r"\bnvapi-[A-Za-z0-9_\-]{16,}\b"),
    ("OPENROUTER_KEY", "high", "ai_api", r"\bsk-or-v1-[A-Za-z0-9]{32,}\b"),
    ("HUGGINGFACE", "high", "ai_api", r"\bhf_[A-Za-z0-9]{30,}\b"),
    ("DIGITALOCEAN", "high", "infra_api", r"\bdop_v1_[a-f0-9]{64}\b"),
    ("NPM_TOKEN", "high", "package_registry", r"\bnpm_[A-Za-z0-9]{36}\b"),
    ("PYPI_TOKEN", "high", "package_registry", r"\bpypi-AgENdGV[A-Za-z0-9_\-]+\b"),
    ("DOCKER_HUB_PAT", "high", "package_registry", r"\bdckr_pat_[A-Za-z0-9_\-]{27,}\b"),
    ("LINEAR_API", "medium", "saas_api", r"\blin_api_[A-Za-z0-9]{40}\b"),
    ("NEWRELIC_LICENSE", "medium", "observability", r"\b(?:NRAA|NRAK|NRBR)-[A-F0-9]{27}\b"),
    ("SENTRY_DSN", "low", "observability", r"https://[a-f0-9]+@o[0-9]+\.ingest\.sentry\.io/[0-9]+"),
    ("DISCORD_BOT", "high", "bot_token", r"\b[MN][A-Za-z\d]{23}\.[\w\-]{6}\.[\w\-]{27}\b"),
    ("TELEGRAM_BOT", "high", "bot_token", r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"),
]

COMPILED = [(n, s, c, re.compile(p)) for (n, s, c, p) in PATTERNS]


def redact_match(raw: str) -> str:
    """Return a non-sensitive redacted preview without exposing full secret material."""
    if len(raw) <= 8:
        return f"<REDACTED:len={len(raw)}>"
    return f"{raw[:4]}...<REDACTED:len={len(raw)}>"


def scan_text(text: str, source: str = "<stdin>") -> Iterator[dict[str, Any]]:
    """Scan *text* and yield redacted secret findings."""
    for line_no, line in enumerate(text.splitlines(), start=1):
        for name, sev, cat, rx in COMPILED:
            for match in rx.finditer(line):
                yield {
                    "pattern": name,
                    "severity": sev,
                    "category": cat,
                    "redacted_preview": redact_match(match.group(0)),
                    "source": source,
                    "line": line_no,
                }


def _iter_safe_files(root: Path) -> list[Path]:
    resolved_root = root.resolve()
    files: list[Path] = []
    for path in root.rglob("*"):
        if path.is_symlink():
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        try:
            resolved = path.resolve()
            if resolved != resolved_root and resolved_root not in resolved.parents:
                continue
        except OSError:
            continue
        if path.is_file():
            files.append(path)
    return files


def scan_path(target: Path) -> list[dict[str, Any]]:
    """Recursively scan a file or directory safely with bounded reads."""
    if target.is_symlink():
        return []
    files = [target] if target.is_file() else _iter_safe_files(target)
    findings: list[dict[str, Any]] = []

    for fpath in files:
        try:
            if fpath.stat().st_size > MAX_READ_BYTES:
                continue
            raw = fpath.read_bytes()
        except OSError:
            continue
        if b"\x00" in raw:
            continue
        text = raw.decode("utf-8", errors="ignore")
        rel = fpath.as_posix()
        findings.extend(scan_text(text, source=rel))
    return findings


def sanitize_har_payload(har_data: dict[str, Any]) -> dict[str, Any]:
    """Return a deep-copied HAR dict with sensitive headers and cookies redacted."""
    cloned = json.loads(json.dumps(har_data))
    entries = cloned.get("log", {}).get("entries", [])
    if not isinstance(entries, list):
        return cloned

    for entry in entries:
        if not isinstance(entry, dict):
            continue
        for side in ("request", "response"):
            msg = entry.get(side)
            if not isinstance(msg, dict):
                continue
            for hdr in msg.get("headers", []):
                if isinstance(hdr, dict) and str(hdr.get("name", "")).lower() in SENSITIVE_HEADERS:
                    hdr["value"] = "<REDACTED>"
            for cookie in msg.get("cookies", []):
                if isinstance(cookie, dict) and "value" in cookie:
                    cookie["value"] = "<REDACTED>"
    return cloned


def main() -> int:
    parser = argparse.ArgumentParser(description="Redacted offline secret scanner and HAR sanitizer.")
    parser.add_argument("paths", nargs="*", help="Files or directories to scan (default: current directory)")
    parser.add_argument("--sanitize-har", help="Path to a .har file to sanitize and print to stdout")
    parser.add_argument("--fail-on-findings", action="store_true", help="Exit 1 if any secret pattern matches")
    args = parser.parse_args()

    if args.sanitize_har:
        har_path = Path(args.sanitize_har).resolve()
        if not har_path.is_file():
            print(f"ERROR: HAR file not found: {har_path}", file=sys.stderr)
            return 2
        har_json = json.loads(har_path.read_text(encoding="utf-8"))
        print(json.dumps(sanitize_har_payload(har_json), indent=2))
        return 0

    targets = [Path(p) for p in args.paths] if args.paths else [Path(".")]
    all_findings: list[dict[str, Any]] = []
    for target in targets:
        if not target.exists():
            print(f"ERROR: Path not found: {target}", file=sys.stderr)
            return 2
        all_findings.extend(scan_path(target))

    print(json.dumps({"findings_count": len(all_findings), "findings": all_findings}, indent=2))
    if args.fail_on_findings and all_findings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
