# LLM Gateway Architecture Blueprint

## 1. Purpose & Target Scope
- **Gateway Role:** `[Local Dev Proxy / Team Router / Remote Messaging Agent Gateway]`
- **Client Compatibility:** `[Anthropic Messages (/v1/messages, /v1/messages/count_tokens) / OpenAI Chat]`
- **Deployment Boundary:** `[Loopback 127.0.0.1 only / Private VPC with TLS + Auth Token]`

## 2. Tiered Model Routing Matrix
| Logical Tier | Env Override | Provider (`provider_id/model`) | Transport Type | Rate Limit / Concurrency |
| :--- | :--- | :--- | :--- | :--- |
| Opus | `MODEL_OPUS` | `...` | `openai_chat \| anthropic_messages` | `...` |
| Sonnet | `MODEL_SONNET` | `...` | `openai_chat \| anthropic_messages` | `...` |
| Haiku | `MODEL_HAIKU` | `...` | `openai_chat \| anthropic_messages` | `...` |
| Fallback | `MODEL` | `...` | `openai_chat \| anthropic_messages` | `...` |

## 3. Layer Boundaries (AST-Enforced)
- `config/`: Environment-backed settings only (zero imports from upper layers).
- `core/`: Neutral protocol conversion, SSE framing, token counting, thinking/tool parsers (zero imports from `api`, `providers`, `messaging`, `cli`, `config`).
- `providers/`: Registry, descriptors, transport adapters, scoped rate limiters.
- `messaging/`: Platform-neutral ABC + Discord/Telegram adapters, tree threading, rate limiter (uses `Protocol` for CLI sessions).
- `api/`: FastAPI/HTTP routes, auth middleware, model router, narrow `providers` facade only.
- `cli/`: Subprocess session manager and PID tree registry.

## 4. Security & Reliability Controls
- **Auth Mode:** `[Mandatory constant-time bearer/x-api-key check]`
- **Allowlists & Workspace:** `[Fail-closed channel/user IDs + resolved ALLOWED_DIR]`
- **Local Optimizations:** `[Prefix detection / Title skip / Suggestion skip — explicit opt-in]`
- **Verification Plan:** `[SSE stream contract tests + AST import-boundary tests + structure_validator.py]`
