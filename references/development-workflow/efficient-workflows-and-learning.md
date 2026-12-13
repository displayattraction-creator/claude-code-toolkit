# Token-Efficient Software Engineering & Persistent Memory Plan

> **Core Rule:** Think once, search precisely, plan briefly, edit minimally, test the fix, and save a concise checkpoint. **Never** sacrifice correctness, security, or required verification to save tokens, and **never** hide failing tests or errors just to shorten output.

---

## 1. Extracted Techniques for Token, Context & Cost Reduction

### A. Graph, Symbol & Repo-Map Indexing (Instead of Re-Reading Repositories)
- Build or query a lightweight symbol/call/dependency map first (classes, exports, routes, tests, infra configs) rather than scanning entire directories on every prompt.
- Retrieve file outlines and symbol definitions/callers first; read only targeted line ranges (`StartLine..EndLine`) needed for the active change.
- Exclude `node_modules/`, `.venv/`, `dist/`, `build/`, coverage reports, generated files, caches, and binary artifacts from every search and context pack.
- Re-read an already inspected file **only** when modified or when downstream edits reveal missing context.

### B. Selective Terminal & Log Compression (Without Hiding Errors)
- Run targeted test files/classes first before triggering whole-repository suites; filter build/test output so passing noise is summarized and failing assertions, stack traces, and exit codes appear immediately.
- Redirect bulky raw build logs to a scratch/log file and read only failure slices into model context.
- Reuse previously passing diagnostic results if no relevant code, config, or environment variables changed.

### C. File-Backed Cross-Session Project Memory (Surviving Context Resets)
Persist institutional repo knowledge in small, selectively updated Markdown docs rather than relying on chat transcripts (see [Project Memory Pack Template](../../templates/project-memory-pack.md)):
- `PROJECT_INDEX.md` — Directory layout, entrypoints, core modules, build/test commands.
- `ARCHITECTURE.md` — Shared services, auth, routing, state/provider boundaries.
- `DECISIONS.md` — Technical tradeoffs & rationale so settled choices aren't re-debated.
- `TASKS.md` — Current objective, completed checkpoints, and exact next inspection target.
- `CHANGELOG.md` — Completed changes, modified files, reused code, and test results.
- `COMPONENT_REGISTRY.md` — Reusable pages, screens, UI widgets, controllers, and services.
- `KNOWN_ISSUES.md` — Verified bugs, exact file/method root causes, and reproduction notes.

Retrieve only the document sections required for the active task rather than loading every memory file on every turn.

### D. Experience-Driven Cost Control (`Micro-Skills`, `Tool Pruning`, `Failure-Loop Guard`)
- **Micro-Skills (Repo Facts):** Record confirmed environment quirks once (e.g., exact test command spelling, pre-build step, required env var *names*) and update or prune stale facts when invalidated by later runs.
- **Tool & Documentation Pruning:** Load only the domain guides and tools required for the active stack (`references/` on-demand loading) instead of keeping unused tool schemas or unrelated guidelines in active context.
- **Failure-Loop Intervention:** If the same fix or assertion fails 2–3 attempts in a row, **stop blind edits immediately**, diagnose the exact failing error and upstream caller, inspect assumptions, and switch to a verified fix instead of deleting or rewriting working features.

---

## 2. Mandatory Execution Rules (All Tasks)

1. **Task-Based Local Research Only:** Understand the request -> search project index/symbols -> inspect existing implementations, prior decisions, and `KNOWN_ISSUES.md` -> plan minimal edits. Use web search only for genuine API/compatibility uncertainty absent from repo docs/code.
2. **No Repeated Coding / Zero Duplicate Implementations:** Before creating any new page, screen, widget, component, API client, controller, provider, DB model, navigation route, or WebView controller, search existing code and extend/reuse what exists.
3. **Minimal-Diff Editing:** Patch only affected lines/hunks; never overwrite whole files when a scoped edit suffices, never leave backup copies inside `src/`, and never rewrite verified passing code.
4. **Targeted Tool Calls:** Batch independent read-only inspections in parallel; avoid repeated `ls`/directory dumps, redundant identical searches, and printing full file contents unnecessarily.
5. **Short Plan Before Implementation:** For non-trivial changes, note `Objective`, `Relevant Files`, `Existing Code Reused`, `Minimal Changes`, and `Targeted Tests`. Execute decisively without re-litigating approved choices.
6. **Root-Cause Test Recovery (`No Blind Rewrites`):** Identify failing test -> read exact error -> trace root cause -> patch minimally -> re-run targeted test -> run broader regression checks before finishing.
7. **Task Checkpoints & Concise Final Report:** Update `TASKS.md` / `CHANGELOG.md` (or repo log) after completion so a fresh session can resume without chat history, and conclude with a concise summary:
   - Completed work
   - Files modified
   - Existing code reused
   - Tests executed
   - Errors remaining / limitations
   - Documentation updated
