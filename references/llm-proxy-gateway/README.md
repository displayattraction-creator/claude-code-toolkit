# LLM Proxy, Multi-Provider Routing & Gateway Engineering

A cross-cutting architectural and security reference module distilled from real-world Anthropic-compatible proxy and remote coding-agent gateway patterns (with MIT-licensed reference attribution to `codeaashu/free-claude-code`, hardened for production security and zero-dependency portability).

## When to Load
Load relevant files in this directory when building, reviewing, or securing:
- An **Anthropic-compatible LLM proxy** or multi-provider router (`OpenAIChat` vs `AnthropicMessages` transports).
- **Tiered model routing** (`opus` / `sonnet` / `haiku` -> provider-specific models) with proactive/reactive rate limiting and concurrency caps.
- **SSE streaming translation**, `<think>...</think>` tag extraction, or heuristic tool-call parsing.
- **Remote agent gateways** (Discord/Telegram bots driving CLI agent subprocesses with tree-based threading and session persistence).
- **AST-enforced import boundaries** separating protocol core, provider adapters, transport/API, and messaging layers.

## Progressive-Disclosure Modules
- [Provider Routing & Rate Limiting](provider-routing-and-rate-limiting.md) — Descriptor-driven `ProviderRegistry`, tiered model routing, scoped state, and 3-layer rate limiting (rolling window + 429 backoff + concurrency semaphore).
- [Anthropic Protocol & Streaming](anthropic-protocol-and-streaming.md) — Neutral protocol layer, SSE block invariants, streaming `<think>` parser, heuristic tool-call parsing risks, and fast-path request optimizations.
- [Remote Messaging & CLI Sessions](remote-messaging-and-cli-sessions.md) — Platform-neutral `MessagingPlatform` ABC, `Protocol` decoupling, tree-based threading, session restoration, and managed subprocess cleanup.
- [Proxy Security & Boundary Contracts](proxy-security-and-boundary-contracts.md) — Hardening checklist (loopback binding, constant-time auth, fail-closed allowlists, workspace confinement, SSRF prevention) and AST layer-boundary enforcement.

## Supporting Assets
- Static Provider Catalog: [`data/llm-provider-catalog.json`](../../data/llm-provider-catalog.json)
- Security Checklist: [`checklists/llm-proxy-security.md`](../../checklists/llm-proxy-security.md)
- Architecture Blueprint Template: [`templates/llm-gateway-architecture.md`](../../templates/llm-gateway-architecture.md)
- Offline Validator, SSE Contract & AST Boundary Checker: [`scripts/validate_llm_proxy.py`](../../scripts/validate_llm_proxy.py)
