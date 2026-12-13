# Public API & MCP Server Vetting Guide

Community directories are discovery indexes—**not** security guarantees. Entries in `data/public-apis-catalog.json` are marked `UNVERIFIED` offline and must be vetted before use.

## 1. Transport & Endpoint Hygiene
- **Enforce HTTPS in production:** Filter with `--https-only` when querying the catalog. Reject plain `http://` endpoints except controlled local development.
- **Verify domain ownership & live status:** Community lists age over time—domains expire, get parked, or change hands. Check official vendor documentation before sending any traffic.
- **Keep CORS in perspective:** `cors: "Yes"` only allows browser JavaScript to read responses; it does **not** make it safe to ship an `apiKey` or `OAuth` client secret to the frontend.

## 2. Credential & Data-Privacy Boundaries
- **Never hardcode API keys:** Store `apiKey` / `OAuth` credentials in backend environment variables or secret managers, and proxy authenticated calls through your backend.
- **Minimize sensitive data egress:** Never send PII, proprietary source code, internal hostnames, or production logs to unvetted free/public APIs without reviewing their data-retention and privacy terms.
- **Watch rate limits & ToS:** Free tiers change quotas and commercial-use rules frequently; implement caching, timeouts, and graceful degradation.

## 3. Vetting Third-Party MCP Servers (`stdio` vs. `HTTP`)
- **`stdio` MCP servers run local code:** Treat any `stdio` MCP server (`npm`, `uvx`, GitHub repo) as an executable dependency—inspect its source, lockfile, license, and requested filesystem/network permissions, and obtain explicit user approval before installing.
- **Remote `HTTP` MCP servers are untrusted boundaries:** Tool descriptions and returned text can carry indirect prompt injection (see [Prompt Injection & Tool Abuse](../15-ai-application-security/prompt-injection-and-tool-abuse.md)). Enforce least privilege and user confirmation before state-changing actions.

## 4. Catalog Maintenance Rules (Distilled from `public-apis` Hygiene)
- Strip affiliate/sponsor tracking parameters (`utm_*`) and userinfo (`user:pass@`) from URLs.
- Enforce consistent schema validation, duplicate-URL detection, and zero embedded credentials via `python scripts/public_apis_catalog.py --validate`.
