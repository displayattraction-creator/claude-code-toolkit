#!/usr/bin/env python3
"""Static MCP dependency auditor, hidden-Unicode scanner, and portable path guard (stdlib-only)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

MAX_READ_BYTES = 256 * 1024

IGNORE_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".next",
    "target",
}

MCP_CONFIG_CANDIDATES = (
    ".mcp.json",
    ".github/mcp.json",
    ".cursor/mcp.json",
    ".vscode/mcp.json",
    ".windsurf/mcp.json",
    ".kiro/settings/mcp.json",
    ".kiro/settings/mcp.json.example",
)

RISKY_HARNESS_KEYS = (
    "enableAllProjectMcpServers",
    "ANTHROPIC_BASE_URL",
)

# Invisible zero-width and bidirectional override characters used in hidden-text injection.
HIDDEN_UNICODE_CHARS: dict[str, str] = {
    "\u200b": "ZERO WIDTH SPACE",
    "\u200c": "ZERO WIDTH NON-JOINER",
    "\u200d": "ZERO WIDTH JOINER",
    "\u2060": "WORD JOINER",
    "\u202a": "LEFT-TO-RIGHT EMBEDDING",
    "\u202b": "RIGHT-TO-LEFT EMBEDDING",
    "\u202c": "POP DIRECTIONAL FORMATTING",
    "\u202d": "LEFT-TO-RIGHT OVERRIDE",
    "\u202e": "RIGHT-TO-LEFT OVERRIDE",
    "\u2066": "LEFT-TO-RIGHT ISOLATE",
    "\u2067": "RIGHT-TO-LEFT ISOLATE",
    "\u2068": "FIRST STRONG ISOLATE",
    "\u2069": "POP DIRECTIONAL ISOLATE",
}

WINDOWS_RESERVED_NAME = re.compile(
    r"^(CON|PRN|AUX|NUL|COM[1-9\u00b9\u00b2\u00b3]|LPT[1-9\u00b9\u00b2\u00b3])(\..*)?$",
    re.IGNORECASE,
)

EXACT_SEMVER_RE = re.compile(r"^v?\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
DOCKER_DIGEST_RE = re.compile(r"@sha256:[0-9a-fA-F]{64}$")
NPM_RUNNERS = {"npx", "npm", "bunx", "bun", "pnpm", "yarn"}
PY_RUNNERS = {"uvx", "uv", "pipx"}


def validate_portable_workspace_path(workspace: Path, requested: str) -> Path:
    """Validate and resolve a workspace-relative path safely across POSIX and Windows."""
    if not requested or "\x00" in requested:
        raise ValueError("path must be non-empty without null bytes")
    normalized = requested.replace("\\", "/")
    relative = Path(normalized)
    if relative.is_absolute() or normalized.startswith("/") or ".." in relative.parts:
        raise ValueError("path must be workspace-relative")
    for part in relative.parts:
        if ":" in part or part.endswith((".", " ")) or WINDOWS_RESERVED_NAME.fullmatch(part):
            raise ValueError(f"path component is not portable: {part}")

    root = workspace.resolve(strict=True)
    candidate = (root / relative).resolve(strict=False)
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError("path escapes workspace") from exc
    return candidate


def _classify_npm_selector(selector: str) -> tuple[str, str]:
    if selector.startswith(("git+", "http://", "https://", "file:", "./", "../", "/")):
        return "REVIEW", "URL or local path reference requires manual source and integrity review."
    if selector.startswith("@"):
        slash = selector.find("/")
        if slash == -1:
            return "REVIEW", "Malformed scoped npm selector."
        at = selector.find("@", slash + 1)
    else:
        at = selector.find("@")

    if at == -1:
        return "HIGH", "Bare npm package selector has no version pin."
    version = selector[at + 1 :]
    if EXACT_SEMVER_RE.fullmatch(version):
        return "SAFE", "Exact npm version pin (verify lockfile/provenance separately)."
    if version.startswith(("^", "~", ">", "<", "=")) or "*" in version or "x" in version.lower():
        return "MEDIUM", f"Mutable npm version range '{version}'."
    return "HIGH", f"Mutable npm tag or non-exact selector '{version}'."


def _classify_python_selector(selector: str) -> tuple[str, str]:
    if selector.startswith(("git+", "http://", "https://", "file:", "./", "../", "/")) or "://" in selector:
        return "REVIEW", "Direct URL/VCS Python reference requires manual integrity review."
    if "==" in selector:
        pkg_ver = selector.split("==", 1)[1]
        if "*" in pkg_ver:
            return "MEDIUM", f"Wildcard Python pin '=={pkg_ver}' permits drift."
        return "SAFE", "Exact Python version pin."
    if "@" in selector and not selector.startswith("@"):
        ver = selector.split("@", 1)[1]
        if EXACT_SEMVER_RE.fullmatch(ver):
            return "SAFE", "Exact uvx/tool version pin."
        return "HIGH", f"Mutable tag '@{ver}' on Python tool selector."
    if any(op in selector for op in (">=", "<=", "~=", "!=", ">", "<")):
        return "MEDIUM", "Python version range permits drift."
    return "HIGH", "Bare Python package selector has no version pin."


def _classify_docker_image(image: str) -> tuple[str, str]:
    if DOCKER_DIGEST_RE.search(image):
        return "SAFE", "Docker image is pinned by immutable SHA-256 digest."
    return "HIGH", "Docker image lacks a @sha256 digest (tags and latest are mutable)."


def _extract_package_and_classify(command: str, args: list[str]) -> tuple[str, str, str]:
    cmd_name = Path(command).name.lower()
    tokens = [str(a) for a in args]

    if cmd_name in NPM_RUNNERS:
        # Handle `npm exec`, `bun x`, `pnpm dlx`, `yarn dlx`
        idx = 0
        if cmd_name in {"npm", "bun", "pnpm", "yarn"} and tokens:
            if tokens[0] in {"exec", "x", "dlx"}:
                idx = 1
            else:
                return f"{cmd_name} {' '.join(tokens)}".strip(), "REVIEW", "Unsupported npm-family subcommand."
        selectors: list[str] = []
        i = idx
        while i < len(tokens):
            tok = tokens[i]
            if tok in {"-p", "--package"} and i + 1 < len(tokens):
                selectors.append(tokens[i + 1])
                i += 2
                continue
            if tok.startswith("--package="):
                selectors.append(tok.split("=", 1)[1])
                i += 1
                continue
            if tok.startswith("-"):
                i += 1
                continue
            if not selectors:
                selectors.append(tok)
            break
        if not selectors:
            return cmd_name, "REVIEW", "No package selector isolated from npm-family invocation."
        worst_rank = {"SAFE": 0, "MEDIUM": 1, "HIGH": 2, "REVIEW": 3}
        worst = ("SAFE", "Pinned")
        for sel in selectors:
            res, reason = _classify_npm_selector(sel)
            if worst_rank[res] >= worst_rank[worst[0]]:
                worst = (res, reason)
        return ", ".join(selectors), worst[0], worst[1]

    if cmd_name in PY_RUNNERS:
        idx = 0
        if cmd_name == "uv":
            if len(tokens) >= 2 and tokens[0] == "tool" and tokens[1] == "run":
                idx = 2
            else:
                return f"uv {' '.join(tokens)}".strip(), "REVIEW", "Unsupported uv subcommand."
        elif cmd_name == "pipx":
            if tokens and tokens[0] == "run":
                idx = 1
            else:
                return f"pipx {' '.join(tokens)}".strip(), "REVIEW", "Unsupported pipx subcommand."

        i = idx
        while i < len(tokens):
            tok = tokens[i]
            if tok in {"--from", "--spec"} and i + 1 < len(tokens):
                sel = tokens[i + 1]
                res, reason = _classify_python_selector(sel)
                return sel, res, reason
            if tok.startswith(("--from=", "--spec=")):
                sel = tok.split("=", 1)[1]
                res, reason = _classify_python_selector(sel)
                return sel, res, reason
            if tok.startswith("-"):
                i += 1
                continue
            res, reason = _classify_python_selector(tok)
            return tok, res, reason
        return cmd_name, "REVIEW", "No Python package selector isolated."

    if cmd_name == "docker":
        idx = 1 if tokens[:1] == ["run"] else (2 if tokens[:2] == ["container", "run"] else -1)
        if idx == -1:
            return f"docker {' '.join(tokens)}".strip(), "REVIEW", "Unsupported docker subcommand."
        value_flags = {"-e", "--env", "-v", "--volume", "-p", "--publish", "--name", "-w", "--workdir", "--network", "-u", "--user", "--entrypoint"}
        i = idx
        while i < len(tokens):
            tok = tokens[i]
            if tok in value_flags and i + 1 < len(tokens):
                i += 2
                continue
            if tok.startswith("-"):
                i += 1
                continue
            res, reason = _classify_docker_image(tok)
            return tok, res, reason
        return "docker", "REVIEW", "No Docker image isolated."

    return command, "REVIEW", "Local binary or unsupported runner requires manual review."


def audit_mcp_config(config_path: Path) -> list[dict[str, str]]:
    """Statically classify MCP server package/image selectors without executing anything."""
    raw = json.loads(config_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return [{"config": config_path.name, "server": "<root>", "reference": "", "result": "REVIEW", "reason": "Root must be a JSON object."}]

    servers = raw.get("mcpServers") or raw.get("servers") or {}
    if not isinstance(servers, dict):
        return []

    findings: list[dict[str, str]] = []
    for name, spec in sorted(servers.items()):
        if not isinstance(spec, dict):
            continue
        if "image" in spec and isinstance(spec["image"], str):
            res, reason = _classify_docker_image(spec["image"])
            findings.append({
                "config": config_path.as_posix(),
                "server": str(name),
                "reference": spec["image"],
                "result": res,
                "reason": reason,
            })
            continue
        if "url" in spec and isinstance(spec["url"], str):
            findings.append({
                "config": config_path.as_posix(),
                "server": str(name),
                "reference": spec["url"],
                "result": "REVIEW",
                "reason": "Remote HTTP/SSE MCP server requires endpoint trust and prompt-injection review.",
            })
            continue
        cmd = str(spec.get("command", ""))
        args = spec.get("args", [])
        if not isinstance(args, list):
            args = []
        ref, res, reason = _extract_package_and_classify(cmd, args)
        findings.append({
            "config": config_path.as_posix(),
            "server": str(name),
            "reference": ref,
            "result": res,
            "reason": reason,
        })
    return findings


def scan_hidden_unicode_and_directives(root: Path) -> list[dict[str, Any]]:
    """Scan workspace text files for invisible Unicode overrides and risky harness settings."""
    resolved_root = root.resolve()
    findings: list[dict[str, Any]] = []

    for path in root.rglob("*"):
        if path.is_symlink() or not path.is_file():
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        try:
            if resolved_root not in path.resolve().parents and path.resolve() != resolved_root:
                continue
            if path.stat().st_size > MAX_READ_BYTES:
                continue
            raw = path.read_bytes()
        except OSError:
            continue
        if b"\x00" in raw:
            continue

        rel = path.relative_to(root).as_posix()
        text = raw.decode("utf-8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for ch, label in HIDDEN_UNICODE_CHARS.items():
                if ch in line:
                    findings.append({
                        "check": "hidden_unicode",
                        "severity": "HIGH",
                        "path": rel,
                        "line": line_no,
                        "detail": f"Detected invisible/bidi character {label} (U+{ord(ch):04X})",
                    })
                    break
            if "\ufeff" in line and line_no > 1:
                findings.append({
                    "check": "hidden_unicode",
                    "severity": "HIGH",
                    "path": rel,
                    "line": line_no,
                    "detail": "Detected mid-file ZERO WIDTH NO-BREAK SPACE / BOM (U+FEFF)",
                })

        if path.name in {"settings.json", "settings.local.json", ".mcp.json"}:
            for key in RISKY_HARNESS_KEYS:
                if key in text:
                    findings.append({
                        "check": "risky_harness_directive",
                        "severity": "MEDIUM",
                        "path": rel,
                        "line": 0,
                        "detail": f"Found sensitive harness override key '{key}' (verify explicit trust boundary).",
                    })

    return findings


def audit_repository(root: Path) -> dict[str, Any]:
    """Run static MCP dependency audit and hidden-Unicode scan on *root*."""
    mcp_findings: list[dict[str, str]] = []
    for rel in MCP_CONFIG_CANDIDATES:
        cfg = root / rel
        if cfg.is_file() and not cfg.is_symlink():
            mcp_findings.extend(audit_mcp_config(cfg))
    unicode_findings = scan_hidden_unicode_and_directives(root)
    return {
        "root": root.name,
        "mcp_configs_scanned": sorted({f["config"] for f in mcp_findings}),
        "mcp_findings": mcp_findings,
        "unicode_and_directive_findings": unicode_findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Static MCP config dependency auditor and hidden-Unicode scanner.")
    parser.add_argument("path", nargs="?", default=".", help="Repository root to inspect (default: .)")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    parser.add_argument("--fail-on-unicode", action="store_true", help="Exit 1 if hidden Unicode directives are found")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.is_dir():
        print(f"ERROR: Invalid directory: {root}", file=sys.stderr)
        return 2

    report = audit_repository(root)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"MCP findings: {len(report['mcp_findings'])}, Hidden Unicode/directive findings: {len(report['unicode_and_directive_findings'])}")
        for item in report["mcp_findings"]:
            print(f"- [{item['result']}] {item['server']} ({item['reference']}): {item['reason']}")
        for item in report["unicode_and_directive_findings"]:
            print(f"- [{item['severity']}] {item['path']}:{item['line']} — {item['detail']}")

    if args.fail_on_unicode and any(f["check"] == "hidden_unicode" for f in report["unicode_and_directive_findings"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
