# Public APIs & MCP Servers Discovery

A sanitized, offline-queryable directory of community-curated public REST APIs and Model Context Protocol (MCP) servers distilled from `public-apis/public-apis` (MIT License), stripped of sponsored ads and tracking query parameters.

## Progressive-Disclosure Rule
**Never load `data/public-apis-catalog.json` directly into an AI context window.** Use the stdlib-only query tool instead:
```bash
# List all available categories and counts
python scripts/public_apis_catalog.py --list-categories

# Search HTTPS-only public APIs with no auth required
python scripts/public_apis_catalog.py --category Security --https-only --auth No --limit 10

# Search community MCP servers by keyword
python scripts/public_apis_catalog.py --mcp --search "security" --limit 10

# Validate catalog integrity and security hygiene
python scripts/public_apis_catalog.py --validate
```

## Reference Guides
- [API & MCP Server Vetting Guide](api-and-mcp-vetting-guide.md) — Mandatory HTTPS, credential, CORS, ToS, prompt-injection, and supply-chain checks before integrating any external API or MCP server.

## Supporting Assets
- Sanitized Catalog: [`data/public-apis-catalog.json`](../../data/public-apis-catalog.json) (`97` MCP servers, `2,701` REST APIs across `51` categories; live endpoints `NOT VERIFIED` offline).
- Offline Query & Hygiene Validator: [`scripts/public_apis_catalog.py`](../../scripts/public_apis_catalog.py)
