# Remote Messaging Gateways & Managed CLI Sessions

Architecture patterns for connecting remote messaging platforms (Discord, Telegram, Slack) to local coding-agent CLI sessions safely.

## 1. Platform-Neutral Messaging & `Protocol` Boundaries
- Define an abstract `MessagingPlatform` interface (`start`, `stop`, `send_message`, `edit_message`, `on_message`) so platform adapters (Discord, Telegram) share identical orchestration, rate limiting, and command dispatch (`/stop`, `/clear`, `/stats`).
- Use `@runtime_checkable` Python `Protocol` interfaces (`CLISession`, `SessionManagerInterface`) in `messaging/` instead of importing `cli/` concrete classes—keeping dependency direction strictly `api.runtime -> (cli, messaging)` with zero circular imports.

## 2. Tree-Based Conversation Threading & Persistence
- Model each user message and bot reply as nodes in a persisted conversation tree:
  - Sending a new top-level message starts a root branch.
  - Replying to any earlier bot message resolves its node and forks or resumes that branch's `session_id` without corrupting sibling threads.
  - Persist tree/session state atomically (e.g., JSON/SQLite state file) so `/stop`, `/clear`, and active session mappings survive server restarts.
- Enforce per-platform rendering profiles (e.g., converting Markdown tables cleanly for Discord vs. Telegram character limits and escaping rules) and per-user/per-channel message rate limiting.

## 3. Voice-Note Intake Abstraction
- Normalize incoming voice attachments through a backend-agnostic transcription interface:
  - **Local offline backend:** Whisper on `cpu` or `cuda` (zero external audio egress, optional `HF_TOKEN` only for model download).
  - **Managed API backend:** Remote ASR (e.g., gRPC Riva/Whisper) only when explicitly enabled (`VOICE_NOTE_ENABLED=true`) and authenticated via secret manager/env.
- Enforce strict file-size, duration, and MIME validation before passing downloaded audio to any decoder (`ffmpeg`/Whisper).

## 4. Managed Subprocess Lifecycle & Cleanup
When an agent gateway spawns CLI child processes:
- Maintain a thread-safe **process registry** (`register_pid` / `unregister_pid`) paired with an `atexit` handler in addition to framework shutdown hooks (`FastAPI` lifespan).
- Terminate **entire process trees** on shutdown or `/stop`:
  - **Windows:** `taskkill /PID <pid> /T /F` (with `shell=False` argument list).
  - **POSIX:** Process-group termination (`os.killpg` / `SIGTERM` followed by `SIGKILL` fallback).
- Track only PIDs spawned by the gateway itself so cleanup can never touch unrelated host processes.
