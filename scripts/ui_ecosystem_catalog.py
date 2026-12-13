#!/usr/bin/env python3
"""Validate and query the sanitized UI & Design-System Ecosystem catalog (stdlib-only)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DEFAULT_CATALOG = Path(__file__).resolve().parents[1] / "data" / "ui-ecosystem-catalog.json"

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
    """Load the UI ecosystem catalog JSON."""
    return json.loads(catalog_path.read_text(encoding="utf-8"))


def validate_catalog(catalog_path: Path = DEFAULT_CATALOG) -> list[str]:
    """Validate schema, URL hygiene, and secret absence in ui-ecosystem-catalog.json."""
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
    for key in ("schema_version", "verification_status", "sources", "items"):
        if key not in data:
            errors.append(f"Missing top-level key '{key}'")

    items = data.get("items")
    if not isinstance(items, list) or not items:
        return [*errors, "'items' must be a non-empty list"]

    required_fields = {"category", "name", "url", "https", "description", "pricing", "license_note", "source_repo"}
    for idx, entry in enumerate(items):
        if not isinstance(entry, dict):
            errors.append(f"items[{idx}] must be an object")
            continue
        missing = required_fields - set(entry.keys())
        if missing:
            errors.append(f"items[{idx}] missing fields: {sorted(missing)}")
            continue
        errors.extend(_check_clean_url(entry.get("url"), f"items[{idx}]"))
        if not isinstance(entry.get("https"), bool):
            errors.append(f"items[{idx}] 'https' must be boolean")

    return errors


def query_catalog(
    data: dict[str, Any],
    *,
    search: str = "",
    category: str = "",
    free_only: bool = False,
    https_only: bool = False,
    limit: int = 15,
) -> dict[str, Any]:
    """Filter UI ecosystem items offline without loading the full catalog into prompt context."""
    term = search.strip().lower()
    cat_filter = category.strip().lower()
    matched: list[dict[str, Any]] = []

    for item in data.get("items", []):
        if cat_filter and cat_filter not in str(item.get("category", "")).lower():
            continue
        if https_only and not item.get("https"):
            continue
        if free_only:
            pricing = str(item.get("pricing", "")).lower()
            if "free" not in pricing or "freemium" in pricing or "paid" in pricing:
                continue
        if term:
            haystack = f"{item.get('category', '')} {item.get('name', '')} {item.get('description', '')}".lower()
            if term not in haystack:
                continue
        matched.append(item)
        if len(matched) >= limit:
            break

    return {
        "verification_status": data.get("verification_status", "UNVERIFIED"),
        "items": matched,
    }


def list_categories(data: dict[str, Any]) -> dict[str, int]:
    """Return sorted UI category counts."""
    counts = Counter(str(item.get("category", "Uncategorized")) for item in data.get("items", []))
    return {k: counts[k] for k in sorted(counts)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and query UI & Design-System Ecosystem catalog.")
    parser.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="Path to ui-ecosystem-catalog.json")
    parser.add_argument("--validate", action="store_true", help="Validate catalog schema and hygiene")
    parser.add_argument("--list-categories", action="store_true", help="List UI categories and counts")
    parser.add_argument("--search", default="", help="Keyword filter on category/name/description")
    parser.add_argument("--category", default="", help="Category substring filter (case-insensitive)")
    parser.add_argument("--free-only", action="store_true", help="Keep only explicitly free items")
    parser.add_argument("--https-only", action="store_true", help="Restrict results to HTTPS URLs")
    parser.add_argument("--limit", type=int, default=15, help="Max results (default: 15)")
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
        print(f"Valid UI ecosystem catalog ({len(data['items'])} entries).")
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
        free_only=args.free_only,
        https_only=args.https_only,
        limit=max(1, args.limit),
    )
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Status: {result['verification_status']}")
        for item in result["items"]:
            print(
                f"- [{item['category']}] {item['name']} ({item['pricing']} | {item['license_note']}): {item['url']} — {item['description']}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
