# Proxy Security & Architecture Boundary Contracts

Mandatory hardening rules and static architectural guardrails for LLM proxies and remote coding-agent gateways.

## 1. Network Binding & Proxy Authentication
- **Loopback by default:** Bind local developer proxies to `127.0.0.1` (not `0.0.0.0`) unless remote access is explicitly required.
- **Fail-closed authentication on shared interfaces:** Never run with an empty `ANTHROPIC_AUTH_TOKEN` on `0.0.0.0` or any publicly reachable port; refuse startup or require authentication when `host != "127.0.0.1"`.
- **Constant-time comparison:** Validate bearer/API-key tokens using `hmac.compare_digest(provided, expected)` rather than `!=` to eliminate timing side channels.
- **Avoid unauthenticated header suffixes:** If supporting per-request model overrides in custom headers or token suffixes (e.g., `token:model`), verify the full secret token strictly *before* parsing any metadata, and prefer an explicit request header or body field over overloaded auth tokens.

## 2. Fail-Closed Remote Bot Authorization & Workspace Isolation
- **Fail-closed allowlists:** Empty `ALLOWED_DISCORD_CHANNELS` or `ALLOWED_TELEGRAM_USER_ID` must deny **all** inbound messages by default—never fall back to "allow everyone."
- **Canonical workspace confinement:** Resolve `CLAUDE_WORKSPACE` and `ALLOWED_DIR` with `Path.resolve()` (never raw string prefix matching) to block `../` traversal and symlink escapes.
- **No secret leakage in logs or errors:** Redact `x-api-key`, `Authorization`, `NVIDIA_NIM_API_KEY`, `OPENROUTER_API_KEY`, `DEEPSEEK_API_KEY`, `DISCORD_BOT_TOKEN`, and `TELEGRAM_BOT_TOKEN` from structured logs and client-facing HTTP error details.

## 3. Outbound SSRF & Upstream Proxy Hygiene
- Read `*_BASE_URL` and `*_PROXY` strictly from trusted server configuration (`.env`/secret manager)—never allow inbound HTTP requests or chat prompts to supply arbitrary `base_url` or `proxy` targets.
- Enforce `http://`/`https://` (or explicitly permitted `socks5://` for proxy config) scheme validation and bounded connect/read/write timeouts (`HTTP_CONNECT_TIMEOUT`, `HTTP_READ_TIMEOUT`, `HTTP_WRITE_TIMEOUT`).

## 4. AST-Enforced Architecture Boundaries
Static AST import-boundary tests prevent layered proxies from collapsing into tangled monoliths:
- `config` must not import `core`, `providers`, `api`, `messaging`, or `cli`.
- `core` (protocol/SSE/parsers) must remain neutral and never import `config`, `providers`, `api`, `messaging`, or `cli`.
- `providers` may depend on `config` and `core`, never on `api`, `messaging`, or `cli`.
- `messaging` may depend on `config` and `core`, never on `api`, `cli`, or `providers`.
- `api` may import only a narrow `providers` facade (e.g., `providers.base`, `providers.exceptions`, `providers.registry`), never provider-specific adapters.

Use `scripts/validate_llm_proxy.py --check-boundaries <repo_root> --rules <rules.json>` to verify these boundaries offline using Python's built-in `ast` module.
