#!/usr/bin/env python3
"""Validate and query the categorized AI Web Platforms & Research Consultation catalog."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DEFAULT_CATALOG = Path(__file__).resolve().parents[1] / "data" / "ai-platforms-catalog.json"

ALLOWED_CATEGORIES = {
    "ai_chatbots_and_assistants",
    "ai_research_and_planning",
    "ai_coding_and_app_development",
    "ai_website_and_ui_ux_design",
    "ai_image_generation",
    "ai_video_generation",
    "ai_voice_and_tts",
    "ai_music_generation",
    "ai_automation_and_agents",
    "ai_models_and_api_platforms",
    "ai_documents_and_presentations",
    "ai_business_and_marketing",
}
ALLOWED_AUTH_EXPECTED = {
    "optional_or_account",
    "account_recommended",
    "account_required",
    "subscription_required",
    "api_key_for_api",
    "account_and_api_key",
    "account_and_subscription",
    "account_and_mcp",
    "no_login_tier",
    "no_login_for_cli",
    "no_login_desktop",
    "self_host_or_cloud",
    "extension_and_account",
    "optional_for_browse",
    "gcp_account_required",
    "info_site",
    "info_or_crm_account",
    "enterprise_account",
}
SECRET_PATTERNS = (
    re.compile(r"\bnvapi-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bsk-(?:or|ant|proj)?-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z\-_]{20,}\b"),
)


def load_catalog(catalog_path: Path = DEFAULT_CATALOG) -> dict[str, Any]:
    return json.loads(catalog_path.read_text(encoding="utf-8"))


def validate_catalog(catalog_path: Path = DEFAULT_CATALOG) -> list[str]:
    errors: list[str] = []
    if not catalog_path.is_file():
        return [f"Missing catalog file: {catalog_path}"]
    try:
        data = load_catalog(catalog_path)
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {catalog_path}: {exc}"]

    if not isinstance(data, dict):
        return ["Top-level catalog JSON must be an object"]

    categories = data.get("categories")
    if not isinstance(categories, dict) or set(categories.keys()) != ALLOWED_CATEGORIES:
        errors.append("Catalog 'categories' must match all 12 canonical AI platform categories")

    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        errors.append("Catalog 'entries' must be a non-empty list")
        return errors

    seen_ids: set[str] = set()
    seen_urls: set[str] = set()
    required_keys = {
        "id",
        "name",
        "url",
        "primary_category",
        "categories",
        "browser_consultable",
        "auth_expected",
        "verification_status",
        "live_reachability",
        "role_summary",
    }

    for idx, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"Entry {idx} is not a JSON object")
            continue
        missing = required_keys - set(entry.keys())
        if missing:
            errors.append(f"Entry {idx} missing fields: {sorted(missing)}")
            continue

        eid = entry["id"]
        if not isinstance(eid, str) or not eid.strip() or eid in seen_ids:
            errors.append(f"Entry {idx} has invalid or duplicate id: {eid!r}")
        else:
            seen_ids.add(eid)

        url = str(entry["url"])
        parsed = urlparse(url)
        if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
            errors.append(f"Entry '{entry.get('name', idx)}' has non-HTTPS or unsafe URL: {url}")
        if parsed.query or parsed.fragment or "utm_" in url.lower():
            errors.append(f"Entry '{entry.get('name', idx)}' URL contains query/fragment/tracking params: {url}")

        norm_url = url.lower().rstrip("/")
        if norm_url in seen_urls:
            errors.append(f"Duplicate canonical URL detected: {url}")
        seen_urls.add(norm_url)

        if entry["primary_category"] not in ALLOWED_CATEGORIES:
            errors.append(f"Entry '{entry['name']}' invalid primary_category: {entry['primary_category']}")
        cats = entry["categories"]
        if not isinstance(cats, list) or not cats or entry["primary_category"] not in cats:
            errors.append(f"Entry '{entry['name']}' categories must include primary_category")
        elif any(c not in ALLOWED_CATEGORIES for c in cats):
            errors.append(f"Entry '{entry['name']}' contains unsupported category in {cats}")

        if not isinstance(entry["browser_consultable"], bool):
            errors.append(f"Entry '{entry['name']}' browser_consultable must be bool")
        if entry["auth_expected"] not in ALLOWED_AUTH_EXPECTED:
            errors.append(f"Entry '{entry['name']}' invalid auth_expected: {entry['auth_expected']}")
        if entry["live_reachability"] not in {"NOT_TESTED", "REACHABLE"}:
            errors.append(f"Entry '{entry['name']}' invalid live_reachability: {entry['live_reachability']}")

        summary = str(entry["role_summary"])
        for pat in SECRET_PATTERNS:
            if pat.search(summary) or pat.search(url):
                errors.append(f"Potential secret pattern detected in entry '{entry['name']}'")

    return errors


def query_catalog(
    data: dict[str, Any],
    *,
    category: str = "",
    search: str = "",
    browser_consultable_only: bool = False,
    limit: int = 25,
) -> list[dict[str, Any]]:
    cat_q = category.strip().lower()
    kw = search.strip().lower()
    results: list[dict[str, Any]] = []
    for entry in data.get("entries", []):
        if cat_q and cat_q not in [c.lower() for c in entry.get("categories", [])]:
            continue
        if browser_consultable_only and not entry.get("browser_consultable", False):
            continue
        if kw:
            hay = " ".join(
                [
                    entry.get("name", ""),
                    entry.get("role_summary", ""),
                    entry.get("url", ""),
                    " ".join(entry.get("categories", [])),
                ]
            ).lower()
            if kw not in hay:
                continue
        results.append(entry)
        if limit > 0 and len(results) >= limit:
            break
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and query AI Web Platforms catalog.")
    parser.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="Path to ai-platforms-catalog.json")
    parser.add_argument("--validate", action="store_true", help="Validate catalog schema and URL hygiene")
    parser.add_argument("--list-categories", action="store_true", help="List counts across all 12 categories")
    parser.add_argument("--category", default="", help="Filter by one of the 12 canonical categories")
    parser.add_argument("--search", default="", help="Keyword filter on name/role/url/categories")
    parser.add_argument("--browser-consultable-only", action="store_true", help="Filter to browser-consultable AI tools")
    parser.add_argument("--limit", type=int, default=25, help="Max results (default: 25)")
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
        print(f"Valid AI platforms catalog ({len(data['entries'])} platforms across {len(data['categories'])} categories).")
        return 0

    data = load_catalog(catalog_path)
    if args.list_categories:
        counts: dict[str, int] = {cat: 0 for cat in sorted(ALLOWED_CATEGORIES)}
        for entry in data["entries"]:
            for cat in entry["categories"]:
                if cat in counts:
                    counts[cat] += 1
        if args.json:
            print(json.dumps(counts, indent=2))
        else:
            for cat, count in sorted(counts.items()):
                print(f"{cat}: {count}")
        return 0

    matches = query_catalog(
        data,
        category=args.category,
        search=args.search,
        browser_consultable_only=args.browser_consultable_only,
        limit=args.limit,
    )
    if args.json:
        print(json.dumps(matches, indent=2))
    else:
        for item in matches:
            tag = "[BROWSER]" if item["browser_consultable"] else "[API/TOOL]"
            print(f"{item['name']} | {', '.join(item['categories'])} {tag} | {item['url']} - {item['role_summary']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
