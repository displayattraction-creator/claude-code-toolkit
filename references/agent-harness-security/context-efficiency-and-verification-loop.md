# Context Efficiency & Multi-Phase Verification Loop

Patterns for keeping coding-agent context windows lean and verifying changes honestly before PRs or releases.

## 1. Iterative Context Retrieval (Max 3 Cycles)
Instead of loading entire repositories or dumping dozens of files into a subagent prompt:
1. **DISPATCH:** Start with targeted file-glob/grep queries matching high-level intent (excluding generated/lock/test bloat unless needed).
2. **EVALUATE:** Score retrieved files (`High` direct implementation, `Medium` related types/patterns, `Low/None` irrelevant) and note explicit context gaps.
3. **REFINE:** Add discovered codebase symbols/terminology and exclude low-relevance directories before the next pass.
4. **LOOP (max 3 cycles):** Proceed with implementation once core gaps are resolved rather than over-searching.

## 2. Six-Phase Pre-PR Verification Loop
Execute verification in order and stop to fix failures early:
1. **Build:** Compile/build target (`set -o pipefail` in bash pipelines so pipe tailing never hides a non-zero build exit code).
2. **Type Check:** Run project type checker (`tsc --noEmit`, `pyright`, `ty`, etc.).
3. **Lint & Format:** Run static linter (`ruff check`, `eslint`, etc.).
4. **Test Suite:** Run unit/integration tests and inspect coverage/regressions.
5. **Security Scan:** Check for secrets (`scripts/secret_scan.py`), unsafe debug sinks, and unpinned MCP configs (`scripts/mcp_and_skill_audit.py`).
6. **Diff Review:** Inspect `git diff --stat` and changed hunks for unintended edits, missing error handling, or leftover temporary artifacts.

## 3. Honest Target Acceptance Reporting
Separate **local verification** from **target/environment verification**:
- Record `PASS` / `FAIL` only for checks actually executed after the final edit.
- When staging/production verification could not run due to lack of access, report `NOT PERFORMED` / `NOT TESTED` explicitly with the exact blocker and next maintainer step—never imply local test passes prove live production acceptance.
