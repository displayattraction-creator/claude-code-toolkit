# Provider Routing & Rate Limiting

Patterns for routing Claude/Anthropic-format client requests cleanly across heterogeneous LLM backends (cloud APIs and local inference engines).

## 1. Descriptor-Driven Provider Registry
Keep provider metadata declarative instead of hardcoding `if/elif` chains across routes:
- **`ProviderDescriptor` fields:** `provider_id`, `transport_type` (`"openai_chat"` | `"anthropic_messages"`), `capabilities` (`chat`, `streaming`, `tools`, `thinking`, `rate_limit`, `native_anthropic`, `local`), `credential_env`, `credential_attr`, `static_credential` (for local servers like LM Studio / llama.cpp), `default_base_url`, `base_url_attr`, and `proxy_attr`.
- **Two transport families:**
  1. `AnthropicMessagesTransport`: Native `/v1/messages` pass-through (e.g., OpenRouter, LM Studio, llama.cpp).
  2. `OpenAIChatTransport`: Translates Anthropic Messages requests/streams to OpenAI Chat Completions (e.g., NVIDIA NIM, DeepSeek).
- **App-scoped vs. process-scoped cache:** Bind the live `ProviderRegistry` to `app.state` in HTTP servers so tests and multi-app instances never leak provider state across requests; keep process-level caches strictly for CLI/script helpers.

## 2. Tiered Model Routing (`provider_id/model_name`)
Clients like Claude Code request logical tiers (`opus`, `sonnet`, `haiku`):
- Map `MODEL_OPUS`, `MODEL_SONNET`, `MODEL_HAIKU` independently, with a required fallback `MODEL`.
- Enforce strict `provider_id/model_name` prefix validation: reject unknown prefixes early rather than guessing a provider.
- Deep-copy the inbound request before rewriting `request.model` to `resolved.provider_model` so observability logs retain both `original_model` and `provider_model`.

## 3. Three-Layer Rate Limiting & Concurrency Control
Protect free-tier and rate-limited upstreams (e.g., 40 req/min) without thundering-herd failures:
1. **Proactive Rolling-Window Throttle:** Track monotonic grant timestamps in a `deque` protected by an `asyncio.Lock`; sleep until the oldest timestamp exits the window when `len(times) >= rate_limit`.
2. **Reactive `429` Backoff:** On upstream HTTP 429 or rate-limit exceptions, set a shared `_blocked_until` monotonic deadline with jittered exponential backoff so queued callers pause cleanly.
3. **Bounded Concurrency Semaphore:** Enforce `max_concurrency` (e.g., 5 simultaneous open streams) independently of requests-per-minute so long-lived streaming responses cannot exhaust sockets or upstream worker slots.
4. **Provider-Scoped Instances:** Key limiters by `(provider_id, config_signature)` so changing one provider's limits or adding a second provider never cross-throttles unrelated backends.

## 4. Supported Reference Provider Profiles
See [`data/llm-provider-catalog.json`](../../data/llm-provider-catalog.json) for the sanitized static catalog covering NVIDIA NIM, OpenRouter, DeepSeek, LM Studio, and llama.cpp—without embedded keys or volatile model-list dumps.
