#!/usr/bin/env python3
"""Validate LLM Proxy & Gateway module, provider catalog, SSE contracts, and AST import boundaries."""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

REQUIRED_LLM_PROXY_FILES = [
    "references/llm-proxy-gateway/README.md",
    "references/llm-proxy-gateway/provider-routing-and-rate-limiting.md",
    "references/llm-proxy-gateway/anthropic-protocol-and-streaming.md",
    "references/llm-proxy-gateway/remote-messaging-and-cli-sessions.md",
    "references/llm-proxy-gateway/proxy-security-and-boundary-contracts.md",
    "data/llm-provider-catalog.json",
    "checklists/llm-proxy-security.md",
    "templates/llm-gateway-architecture.md",
]

REQUIRED_PROVIDER_FIELDS = {
    "provider_id",
    "display_name",
    "transport_type",
    "auth_mode",
    "credential_env",
    "default_base_url",
    "capabilities",
    "security_notes",
}

ALLOWED_TRANSPORTS = {"openai_chat", "anthropic_messages"}
ALLOWED_AUTH_MODES = {"api_key_env", "local_no_key"}

SECRET_PATTERNS = (
    re.compile(r"\bnvapi-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bsk-(?:or|ant|proj)?-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z\-_]{20,}\b"),
)

DELTA_TYPE_BY_BLOCK = {
    "text": "text_delta",
    "thinking": "thinking_delta",
    "tool_use": "input_json_delta",
}


@dataclass(frozen=True)
class SSEEvent:
    """Single parsed Server-Sent Event frame."""

    event: str
    data: dict[str, Any]


def validate_llm_proxy_files(repo_root: Path) -> list[str]:
    """Return missing or empty LLM proxy reference/template files."""
    errors: list[str] = []
    for rel_path in REQUIRED_LLM_PROXY_FILES:
        full_path = repo_root / rel_path
        if not full_path.is_file():
            errors.append(f"Missing required LLM proxy file: {rel_path}")
        elif full_path.stat().st_size == 0:
            errors.append(f"Empty LLM proxy file: {rel_path}")
    return errors


def validate_provider_catalog(catalog_path: Path) -> list[str]:
    """Validate static LLM provider catalog structure and ensure no secrets are embedded."""
    if not catalog_path.is_file():
        return [f"Provider catalog not found: {catalog_path}"]

    raw_text = catalog_path.read_text(encoding="utf-8")
    for pattern in SECRET_PATTERNS:
        if pattern.search(raw_text):
            return [f"Potential secret literal detected in {catalog_path}"]

    try:
        payload = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {catalog_path}: {exc}"]

    if not isinstance(payload, dict):
        return [f"Catalog root must be a JSON object in {catalog_path}"]

    providers = payload.get("providers")
    if not isinstance(providers, list) or not providers:
        return [f"'providers' must be a non-empty list in {catalog_path}"]

    errors: list[str] = []
    seen_ids: set[str] = set()
    for idx, entry in enumerate(providers):
        if not isinstance(entry, dict):
            errors.append(f"Provider entry at index {idx} must be an object")
            continue

        missing = REQUIRED_PROVIDER_FIELDS - set(entry.keys())
        if missing:
            errors.append(f"Provider '{entry.get('provider_id', idx)}' missing fields: {sorted(missing)}")
            continue

        pid = entry["provider_id"]
        if not isinstance(pid, str) or not re.fullmatch(r"[a-z][a-z0-9_]*", pid):
            errors.append(f"Invalid provider_id '{pid}' at index {idx}")
        elif pid in seen_ids:
            errors.append(f"Duplicate provider_id '{pid}'")
        seen_ids.add(str(pid))

        if entry["transport_type"] not in ALLOWED_TRANSPORTS:
            errors.append(f"Unsupported transport_type '{entry['transport_type']}' for '{pid}'")
        if entry["auth_mode"] not in ALLOWED_AUTH_MODES:
            errors.append(f"Unsupported auth_mode '{entry['auth_mode']}' for '{pid}'")
        if not isinstance(entry["capabilities"], list) or not entry["capabilities"]:
            errors.append(f"Provider '{pid}' must declare non-empty capabilities")
        if not isinstance(entry["security_notes"], list) or not entry["security_notes"]:
            errors.append(f"Provider '{pid}' must declare non-empty security_notes")

    return errors


def parse_sse_text(text: str) -> list[SSEEvent]:
    """Parse SSE text into structured events."""
    events: list[SSEEvent] = []
    current_event = ""
    data_parts: list[str] = []

    def _flush() -> None:
        if not current_event and not data_parts:
            return
        joined = "\n".join(data_parts)
        try:
            parsed = json.loads(joined) if joined else {}
            data = parsed if isinstance(parsed, dict) else {"value": parsed}
        except json.JSONDecodeError:
            data = {"raw": joined}
        events.append(SSEEvent(event=current_event, data=data))

    for line in text.splitlines():
        stripped = line.rstrip("\r\n")
        if stripped == "":
            _flush()
            current_event = ""
            data_parts = []
            continue
        if stripped.startswith("event:"):
            current_event = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("data:"):
            data_parts.append(stripped.split(":", 1)[1].strip())

    _flush()
    return events


def validate_anthropic_sse_text(text: str, *, allow_error: bool = False) -> list[str]:
    """Verify Anthropic SSE stream invariants without raising on caller input."""
    events = parse_sse_text(text)
    if not events:
        return ["SSE stream produced no events"]

    errors: list[str] = []
    names = [ev.event for ev in events]
    if "message_start" not in names:
        errors.append("Missing 'message_start' event")
    if names[-1] != "message_stop":
        errors.append(f"Final SSE event must be 'message_stop', got '{names[-1]}'")

    open_blocks: dict[int, str] = {}
    seen_blocks: set[int] = set()

    for ev in events:
        if ev.event == "error" and not allow_error:
            errors.append(f"Unexpected SSE error event: {ev.data}")
            continue

        if ev.event == "content_block_start":
            idx = ev.data.get("index")
            block = ev.data.get("content_block")
            if not isinstance(idx, int):
                errors.append(f"content_block_start missing integer index: {ev.data}")
                continue
            if not isinstance(block, dict):
                errors.append(f"content_block_start missing content_block dict: {ev.data}")
                continue
            btype = block.get("type")
            if btype not in DELTA_TYPE_BY_BLOCK:
                errors.append(f"Unsupported content_block type '{btype}' at index {idx}")
                continue
            if idx in open_blocks:
                errors.append(f"Content block {idx} started twice without closing")
            if idx in seen_blocks:
                errors.append(f"Content block index {idx} reused after close")
            open_blocks[idx] = str(btype)
            seen_blocks.add(idx)

        elif ev.event == "content_block_delta":
            idx = ev.data.get("index")
            delta = ev.data.get("delta")
            if not isinstance(idx, int) or idx not in open_blocks:
                errors.append(f"content_block_delta targets unopened block {idx}")
                continue
            if not isinstance(delta, dict):
                errors.append(f"content_block_delta missing delta dict at block {idx}")
                continue
            dtype = delta.get("type")
            expected = DELTA_TYPE_BY_BLOCK[open_blocks[idx]]
            if dtype != expected:
                errors.append(f"Block {idx} ({open_blocks[idx]}) expects '{expected}', got '{dtype}'")

        elif ev.event == "content_block_stop":
            idx = ev.data.get("index")
            if not isinstance(idx, int) or idx not in open_blocks:
                errors.append(f"content_block_stop targets unopened block {idx}")
                continue
            open_blocks.pop(idx)

    for unclosed in sorted(open_blocks):
        errors.append(f"Content block {unclosed} was never closed with content_block_stop")

    return errors


def _extract_import_targets(py_file: Path, project_root: Path) -> list[tuple[str, str]]:
    """Return ``(module, symbol_qualified)`` pairs for each import in *py_file*."""
    source = py_file.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(py_file))
    rel_parts = py_file.relative_to(project_root).with_suffix("").parts
    current_pkg = list(rel_parts[:-1])

    targets: list[tuple[str, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.append((alias.name, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.level > 0:
                up = node.level - 1
                base = current_pkg[: len(current_pkg) - up] if up <= len(current_pkg) else []
                target = ".".join([*base, node.module]) if node.module else ".".join(base)
            else:
                target = node.module or ""
            if target:
                for alias in node.names:
                    sym = f"{target}.{alias.name}" if alias.name != "*" else target
                    targets.append((target, sym))
    return targets


def check_import_boundaries(
    project_root: Path,
    rules: dict[str, dict[str, list[str]]],
) -> list[str]:
    """Check Python package import boundaries using static AST parsing.

    Each rule maps a top-level package directory name to:
      - ``forbidden_prefixes``: module prefixes that must not be imported
      - ``allowed_submodules`` (optional): specific submodules exempt from a forbidden prefix
    """
    violations: list[str] = []
    for pkg_name, rule in sorted(rules.items()):
        pkg_dir = project_root / pkg_name
        if not pkg_dir.is_dir():
            continue
        forbidden = tuple(rule.get("forbidden_prefixes", []))
        allowed = set(rule.get("allowed_submodules", []))

        for py_file in sorted(pkg_dir.rglob("*.py")):
            if py_file.is_symlink():
                continue
            rel = py_file.relative_to(project_root).as_posix()
            for mod, sym in _extract_import_targets(py_file, project_root):
                if mod in allowed or sym in allowed:
                    continue
                for prefix in forbidden:
                    clean_prefix = prefix.rstrip(".")
                    if mod == clean_prefix or mod.startswith(f"{clean_prefix}."):
                        # Avoid flagging `from pkg import sub` when `pkg.sub` is explicitly allowed.
                        if mod == clean_prefix and any(a.startswith(f"{clean_prefix}.") for a in allowed) and sym in allowed:
                            continue
                        violations.append(f"{rel}: forbidden import '{mod}' (matches '{clean_prefix}')")
                        break
    return sorted(set(violations))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate LLM Proxy & Gateway module, provider catalog, SSE streams, and AST import boundaries."
    )
    parser.add_argument("--repo-root", default=".", help="Path to repository root.")
    parser.add_argument("--sse-file", help="Optional path to an Anthropic SSE capture file to validate.")
    parser.add_argument("--check-boundaries", help="Optional Python project root to AST-scan.")
    parser.add_argument("--rules", help="JSON file defining AST import-boundary rules.")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    errors = validate_llm_proxy_files(repo_root)
    errors.extend(validate_provider_catalog(repo_root / "data" / "llm-provider-catalog.json"))

    if args.sse_file:
        sse_path = Path(args.sse_file).resolve()
        if not sse_path.is_file():
            errors.append(f"SSE file not found: {sse_path}")
        else:
            errors.extend(validate_anthropic_sse_text(sse_path.read_text(encoding="utf-8")))

    if args.check_boundaries:
        target_root = Path(args.check_boundaries).resolve()
        if not args.rules:
            errors.append("--rules is required when --check-boundaries is provided")
        else:
            rules_path = Path(args.rules).resolve()
            rules_data = json.loads(rules_path.read_text(encoding="utf-8"))
            errors.extend(check_import_boundaries(target_root, rules_data))

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print("Valid LLM Proxy & Gateway integration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
