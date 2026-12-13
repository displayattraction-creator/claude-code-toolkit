# Anthropic Protocol, SSE & Thinking/Tool Translation

Design invariants for translating between Anthropic Messages (`/v1/messages`, `/v1/messages/count_tokens`) and OpenAI-compatible or local backends.

## 1. Neutral Protocol Layer (`core/anthropic/`)
- Keep protocol conversion, SSE framing, token estimation, thinking-tag parsing, and user-facing error sanitization in a **neutral core package** with zero imports from `api/`, `providers/`, `messaging/`, `cli/`, or `config/`.
- Never let one provider adapter import helpers from another provider adapter; share everything via the neutral protocol layer.

## 2. Anthropic SSE Stream Contract Invariants
Every streamed `/v1/messages` response must uphold these structural invariants (verifiable offline via `scripts/validate_llm_proxy.py --sse-file <path>`):
1. Stream is non-empty, contains `message_start`, and ends with `message_stop`.
2. Each `content_block_start` opens a `content_block` of type `"text"`, `"thinking"`, or `"tool_use"` at an `index` that is neither currently open nor previously closed (no index reuse).
3. Every `content_block_delta` targets an open block `index` and matches its block type:
   - `"text"` -> `"text_delta"`
   - `"thinking"` -> `"thinking_delta"`
   - `"tool_use"` -> `"input_json_delta"`
4. Every opened block is closed by `content_block_stop` before stream completion, and unexpected `error` events fail the contract unless explicitly permitted.

## 3. Streaming `<think>...</think>` & `reasoning_content` Handling
- Open-weights reasoning models often emit `<think>...</think>` inline inside text deltas or via a separate `reasoning_content` field.
- Implement a **chunk-boundary-safe state machine** (`ThinkTagParser`):
  - Buffer trailing `<` prefixes (e.g., `<`, `<th`, `</thi`) at chunk ends until the next chunk confirms whether it is a tag or plain text.
  - Handle orphan `</think>` tags gracefully without crashing or leaking raw closing tags.
  - Gate thinking emission behind a single normalized config flag (e.g., `ENABLE_THINKING`) across all transports.

## 4. Heuristic Tool-Call Parsing & Security Caveats
- Some OpenAI-compatible or local models emit tool invocations as plain text (e.g., `● <function=...>`, `<parameter=...>`, or control tokens `<|...|>`).
- **Control-token buffering:** Strip `<|...|>` tokens safely by holding incomplete `<|` tails across chunk boundaries.
- **Security Warning (Prompt Injection / Tool Spoofing):**
  - Never treat heuristic text matches as trusted authorization to run tools.
  - Validate parsed JSON arguments strictly against the declared tool schema (e.g., verify required fields like `url` or `query` exist and are of expected types).
  - Keep tool execution subject to the host client's normal approval gates and server-side authorization rules (see [Prompt Injection & Tool Abuse](../15-ai-application-security/prompt-injection-and-tool-abuse.md)).

## 5. Local Fast-Path Request Optimizations
Coding clients (like Claude Code) send frequent auxiliary requests that consume upstream quota:
- **Safe local fast-paths (opt-in flags):** Command prefix extraction (`FAST_PREFIX_DETECTION`), filepath extraction from shell commands, title generation skip, and prompt suggestion skip.
- **Security caveat on probe mocking:** Intercepting network/quota probe requests (`ENABLE_NETWORK_PROBE_MOCK`) is useful only for known local client compatibility; never mock health or security probes in production monitoring or security verification workflows.
