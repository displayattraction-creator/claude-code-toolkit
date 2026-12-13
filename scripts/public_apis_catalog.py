#!/usr/bin/env python3
"""Validate and query the sanitized Public APIs & MCP Servers catalog (stdlib-only)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DEFAULT_CATALOG = Path(__file__).resolve().parents[1] / "data" / "public-apis-catalog.json"

ALLOWED_CORS = {"Yes", "No", "Unknown"}
SECRET_PATTERNS = (
    re.compile(r"\bnvapi-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bsk-(?:or|ant|proj)?-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z\-_]{20,}\b"),
)


def _check_clean_url(url: Any, label: str) -> list[str]:
    if not isinstance(url, str) or not url:
        return [f"{label}: missing URL"]
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return [f"{label}: invalid http(s) URL '{url}'"]
    if parsed.username or parsed.password:
        return [f"{label}: embedded credentials in URL '{url}'"]
    if "utm_" in parsed.query.lower():
        return [f"{label}: tracking query parameter detected in '{url}'"]
    return []


def load_catalog(catalog_path: Path = DEFAULT_CATALOG) -> dict[str, Any]:
    """Load the JSON catalog from disk."""
    return json.loads(catalog_path.read_text(encoding="utf-8"))


def validate_catalog(catalog_path: Path = DEFAULT_CATALOG) -> list[str]:
    """Validate schema, URL hygiene, and secret absence in public-apis-catalog.json."""
    if not catalog_path.is_file():
        return [f"Catalog not found: {catalog_path}"]

    raw_text = catalog_path.read_text(encoding="utf-8")
    for pattern in SECRET_PATTERNS:
        if pattern.search(raw_text):
            return [f"Potential secret literal detected in {catalog_path}"]

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {catalog_path}: {exc}"]

    if not isinstance(data, dict):
        return ["Catalog root must be a JSON object"]

    errors: list[str] = []
    for key in ("schema_version", "verification_status", "mcp_servers", "apis"):
        if key not in data:
            errors.append(f"Missing top-level key '{key}'")

    mcp_servers = data.get("mcp_servers")
    apis = data.get("apis")
    if not isinstance(mcp_servers, list) or not mcp_servers:
        errors.append("'mcp_servers' must be a non-empty list")
        mcp_servers = []
    if not isinstance(apis, list) or not apis:
        errors.append("'apis' must be a non-empty list")
        apis = []

    for idx, entry in enumerate(mcp_servers):
        if not isinstance(entry, dict):
            errors.append(f"mcp_servers[{idx}] must be an object")
            continue
        for field in ("name", "url", "description", "auth", "transport"):
            if field not in entry:
                errors.append(f"mcp_servers[{idx}] missing '{field}'")
        errors.extend(_check_clean_url(entry.get("url"), f"mcp_servers[{idx}]"))
        for inst in entry.get("install", []):
            if isinstance(inst, dict):
                errors.extend(_check_clean_url(inst.get("url"), f"mcp_servers[{idx}].install"))
        if not isinstance(entry.get("transport"), list) or not entry.get("transport"):
            errors.append(f"mcp_servers[{idx}] transport must be a non-empty list")

    for idx, entry in enumerate(apis):
        if not isinstance(entry, dict):
            errors.append(f"apis[{idx}] must be an object")
            continue
        for field in ("category", "name", "url", "description", "auth", "https", "cors"):
            if field not in entry:
                errors.append(f"apis[{idx}] missing '{field}'")
        errors.extend(_check_clean_url(entry.get("url"), f"apis[{idx}]"))
        if not isinstance(entry.get("https"), bool):
            errors.append(f"apis[{idx}] 'https' must be boolean")
        if entry.get("cors") not in ALLOWED_CORS:
            errors.append(f"apis[{idx}] invalid cors '{entry.get('cors')}'")

    return errors


def query_catalog(
    data: dict[str, Any],
    *,
    search: str = "",
    category: str = "",
    auth: str = "",
    https_only: bool = False,
    cors_yes: bool = False,
    mcp_only: bool = False,
    limit: int = 20,
) -> dict[str, Any]:
    """Filter public APIs and/or MCP servers offline without dumping the full file."""
    term = search.strip().lower()
    cat_filter = category.strip().lower()
    auth_filter = auth.strip().lower()

    matched_mcp: list[dict[str, Any]] = []
    if mcp_only or not cat_filter:
        for item in data.get("mcp_servers", []):
            if auth_filter and str(item.get("auth", "")).lower() != auth_filter:
                continue
            if https_only and not str(item.get("url", "")).startswith("https://"):
                continue
            if term:
                haystack = f"{item.get('name', '')} {item.get('description', '')}".lower()
                if term not in haystack:
                    continue
            matched_mcp.append(item)
            if len(matched_mcp) >= limit:
                break

    matched_apis: list[dict[str, Any]] = []
    if not mcp_only:
        for item in data.get("apis", []):
            if cat_filter and str(item.get("category", "")).lower() != cat_filter:
                continue
            if auth_filter and str(item.get("auth", "")).lower() != auth_filter:
                continue
            if https_only and not item.get("https"):
                continue
            if cors_yes and item.get("cors") != "Yes":
                continue
            if term:
                haystack = (
                    f"{item.get('category', '')} {item.get('name', '')} {item.get('description', '')}"
                ).lower()
                if term not in haystack:
                    continue
            matched_apis.append(item)
            if len(matched_apis) >= limit:
                break

    return {
        "verification_status": data.get("verification_status", "UNVERIFIED"),
        "mcp_servers": matched_mcp[:limit],
        "apis": matched_apis[:limit],
    }


def list_categories(data: dict[str, Any]) -> dict[str, int]:
    """Return category counts including MCP Servers."""
    counts = Counter(str(item.get("category", "Uncategorized")) for item in data.get("apis", []))
    ordered = {"MCP Servers": len(data.get("mcp_servers", []))}
    for cat in sorted(counts):
        ordered[cat] = counts[cat]
    return ordered


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and query Public APIs & MCP Servers catalog.")
    parser.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="Path to public-apis-catalog.json")
    parser.add_argument("--validate", action="store_true", help="Validate catalog schema and hygiene")
    parser.add_argument("--list-categories", action="store_true", help="List categories and entry counts")
    parser.add_argument("--search", default="", help="Keyword filter on name/description/category")
    parser.add_argument("--category", default="", help="Exact category name (case-insensitive)")
    parser.add_argument("--auth", default="", help="Filter by auth mode (e.g., No, apiKey, OAuth)")
    parser.add_argument("--https-only", action="store_true", help="Restrict results to HTTPS endpoints")
    parser.add_argument("--cors-yes", action="store_true", help="Restrict REST APIs to cors == Yes")
    parser.add_argument("--mcp", action="store_true", help="Search MCP Servers only")
    parser.add_argument("--limit", type=int, default=15, help="Max results per section (default: 15)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    catalog_path = Path(args.catalog).resolve()
    if args.validate:
        errors = validate_catalog(catalog_path)
        if errors:
            for err in errors[:25]:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        data = load_catalog(catalog_path)
        print(
            f"Valid Public APIs catalog ({len(data['mcp_servers'])} MCP servers, {len(data['apis'])} APIs)."
        )
        return 0

    data = load_catalog(catalog_path)
    if args.list_categories:
        cats = list_categories(data)
        if args.json:
            print(json.dumps(cats, indent=2))
        else:
            for name, count in cats.items():
                print(f"{name}: {count}")
        return 0

    result = query_catalog(
        data,
        search=args.search,
        category=args.category,
        auth=args.auth,
        https_only=args.https_only,
        cors_yes=args.cors_yes,
        mcp_only=args.mcp,
        limit=max(1, args.limit),
    )
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Status: {result['verification_status']}")
        if result["mcp_servers"]:
            print(f"\nMCP Servers ({len(result['mcp_servers'])}):")
            for item in result["mcp_servers"]:
                print(f"- {item['name']} [{item['auth']} | {', '.join(item['transport'])}]: {item['url']} — {item['description']}")
        if result["apis"]:
            print(f"\nPublic APIs ({len(result['apis'])}):")
            for item in result["apis"]:
                print(
                    f"- [{item['category']}] {item['name']} [auth={item['auth']}, https={item['https']}, cors={item['cors']}]: {item['url']} — {item['description']}"
                )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
