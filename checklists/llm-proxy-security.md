# LLM Proxy & Remote Agent Gateway Security Checklist

Use this checklist when designing, deploying, or auditing an Anthropic/OpenAI-compatible LLM proxy or remote CLI gateway.

## Network & Authentication
- [ ] Server binds to `127.0.0.1` by default; `0.0.0.0` binding fails closed unless `ANTHROPIC_AUTH_TOKEN` (or stronger mTLS/OIDC auth) is configured.
- [ ] API token verification uses `hmac.compare_digest` (constant-time comparison).
- [ ] Client error responses (`401`/`503`) and server logs never echo API keys, bot tokens, or full `Authorization` headers.

## Provider Routing & Rate Limiting
- [ ] Model references strictly validate `provider_id/model_name` against an explicit `PROVIDER_DESCRIPTORS` allowlist.
- [ ] `*_BASE_URL` and `*_PROXY` are read from server config only—never overridden by inbound request bodies or prompts (SSRF protection).
- [ ] Proactive rolling-window throttle, reactive `429` exponential backoff, and bounded `max_concurrency` semaphore are enabled per provider scope.
- [ ] HTTP client enforces explicit connect, read, and write timeouts.

## Protocol Translation, Thinking & Tool Parsing
- [ ] SSE streams pass structural contract checks (`message_start` -> valid non-reused `content_block_*` -> `message_stop`).
- [ ] Streaming `<think>...</think>` and `<|...|>` control-token parsers buffer partial tag prefixes across chunk boundaries.
- [ ] Heuristic text-to-tool-call outputs are strictly schema-validated and gated by host/user tool approval—never auto-executed without authorization.

## Remote Messaging & CLI Subprocess Safety
- [ ] `ALLOWED_DISCORD_CHANNELS` / `ALLOWED_TELEGRAM_USER_ID` fail closed (empty allowlist denies all messages).
- [ ] `CLAUDE_WORKSPACE` and `ALLOWED_DIR` are verified with `Path.resolve()` against directory traversal and symlink escapes.
- [ ] Spawned CLI subprocesses are tracked in a PID registry with `atexit` + full process-tree termination (`taskkill /T /F` on Windows, `killpg` on POSIX).
- [ ] Local `.env` files are gitignored; only `.env.example` with empty placeholder values is committed.
