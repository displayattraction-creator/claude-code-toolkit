#!/usr/bin/env python3
"""Validate and query the verified Engineering & Security Tooling catalog (stdlib-only)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DEFAULT_CATALOG = Path(__file__).resolve().parents[1] / "data" / "engineering-tooling-catalog.json"

ALLOWED_PILLARS = {
    "security",
    "color_design",
    "icons",
    "qa_testing",
    "secret_scanning",
    "notifications",
    "media_moderation",
    "text_moderation_and_e2ee",
    "mobile_and_autonomous_qa",
    "seo_geo_and_discovery",
    "ads_and_marketing_analytics",
    "programmatic_video_and_animation",
    "neural_tts_and_voice",
    "generative_image_and_video",
    "self_hosted_paas_and_proxy",
    "self_hosted_baas_and_data",
    "self_hosted_observability",
    "android_diagnostics_and_performance",
}
ALLOWED_STATUSES = {"VERIFIED_REPO", "VERIFIED_REFERENCE", "ORG_URL_ONLY", "UNAVAILABLE_OR_NOT_FOUND"}
SECRET_PATTERNS = (
    re.compile(r"\bnvapi-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bsk-(?:or|ant|proj)?-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z\-_]{20,}\b"),
)


def load_catalog(catalog_path: Path = DEFAULT_CATALOG) -> dict[str, Any]:
    """Load engineering-tooling-catalog.json from disk."""
    return json.loads(catalog_path.read_text(encoding="utf-8"))


def validate_catalog(catalog_path: Path = DEFAULT_CATALOG) -> list[str]:
    """Validate schema, URL hygiene, license metadata, and secret absence."""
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
    for key in ("schema_version", "verification_note", "entries"):
        if key not in data:
            errors.append(f"Missing top-level key '{key}'")

    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        return [*errors, "'entries' must be a non-empty list"]

    required_fields = {"pillar", "subcategory", "name", "url", "repo_status", "license", "osi_permissive", "description"}
    for idx, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"entries[{idx}] must be an object")
            continue
        missing = required_fields - set(entry.keys())
        if missing:
            errors.append(f"entries[{idx}] missing fields: {sorted(missing)}")
            continue
        if entry["pillar"] not in ALLOWED_PILLARS:
            errors.append(f"entries[{idx}] invalid pillar '{entry['pillar']}'")
        if entry["repo_status"] not in ALLOWED_STATUSES:
            errors.append(f"entries[{idx}] invalid repo_status '{entry['repo_status']}'")
        if not isinstance(entry["osi_permissive"], bool):
            errors.append(f"entries[{idx}] 'osi_permissive' must be boolean")

        parsed = urlparse(str(entry["url"]))
        if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
            errors.append(f"entries[{idx}] invalid HTTPS URL '{entry['url']}'")
        if "utm_" in parsed.query.lower():
            errors.append(f"entries[{idx}] tracking query parameter detected in '{entry['url']}'")

    return errors


def query_catalog(
    data: dict[str, Any],
    *,
    pillar: str = "",
    search: str = "",
    osi_permissive_only: bool = False,
    verified_only: bool = False,
    limit: int = 25,
) -> list[dict[str, Any]]:
    """Filter engineering tooling entries offline."""
    p_filter = pillar.strip().lower()
    term = search.strip().lower()
    results: list[dict[str, Any]] = []

    for entry in data.get("entries", []):
        if p_filter and str(entry.get("pillar", "")).lower() != p_filter:
            continue
        if osi_permissive_only and not entry.get("osi_permissive"):
            continue
        if verified_only and entry.get("repo_status") not in {"VERIFIED_REPO", "VERIFIED_REFERENCE"}:
            continue
        if term:
            haystack = (
                f"{entry.get('pillar', '')} {entry.get('subcategory', '')} "
                f"{entry.get('name', '')} {entry.get('description', '')} {entry.get('license', '')}"
            ).lower()
            if term not in haystack:
                continue
        results.append(entry)
        if len(results) >= limit:
            break
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and query Engineering & Security Tooling catalog.")
    parser.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="Path to engineering-tooling-catalog.json")
    parser.add_argument("--validate", action="store_true", help="Validate catalog schema and hygiene")
    parser.add_argument("--list-pillars", action="store_true", help="List pillar counts")
    parser.add_argument(
        "--pillar",
        default="",
        help="Filter by pillar (security, color_design, icons, qa_testing, secret_scanning, notifications, media_moderation, text_moderation_and_e2ee, mobile_and_autonomous_qa, seo_geo_and_discovery, ads_and_marketing_analytics, programmatic_video_and_animation, neural_tts_and_voice, generative_image_and_video, self_hosted_paas_and_proxy, self_hosted_baas_and_data, self_hosted_observability, android_diagnostics_and_performance)",
    )
    parser.add_argument("--search", default="", help="Keyword filter on name/subcategory/description/license")
    parser.add_argument("--osi-permissive-only", action="store_true", help="Restrict to MIT/Apache-2.0/ISC/BSD/MPL-2.0")
    parser.add_argument("--verified-only", action="store_true", help="Restrict to verified repositories")
    parser.add_argument("--limit", type=int, default=20, help="Max results (default: 20)")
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
        print(f"Valid engineering tooling catalog ({len(data['entries'])} entries).")
        return 0

    data = load_catalog(catalog_path)
    if args.list_pillars:
        counts = Counter(str(e.get("pillar", "")) for e in data.get("entries", []))
        if args.json:
            print(json.dumps(dict(sorted(counts.items())), indent=2))
        else:
            for k, v in sorted(counts.items()):
                print(f"{k}: {v}")
        return 0

    matches = query_catalog(
        data,
        pillar=args.pillar,
        search=args.search,
        osi_permissive_only=args.osi_permissive_only,
        verified_only=args.verified_only,
        limit=max(1, args.limit),
    )
    if args.json:
        print(json.dumps({"verification_note": data.get("verification_note", ""), "entries": matches}, indent=2))
    else:
        print(f"Note: {data.get('verification_note', '')}")
        for e in matches:
            print(f"- [{e['pillar']}/{e['subcategory']}] {e['name']} ({e['repo_status']} | {e['license']}): {e['url']} — {e['description']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
