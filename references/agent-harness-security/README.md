# Agent Harness Hardening, MCP Dependency Review & Context Engineering

A cross-cutting module distilled from `affaan-m/ECC` (`Everything Claude Code`, MIT License), focusing strictly on **agent runtime isolation, static MCP dependency pinning, hidden-payload defense, iterative context retrieval, and multi-phase verification loops**—without multi-IDE shim bloat.

## When to Load
Load relevant files in this directory when:
- Hardening an AI coding agent harness, autonomous worker loop, hook pipeline, or workspace filesystem boundary.
- Statically auditing `.mcp.json` / IDE MCP configurations before approval or in CI.
- Optimizing subagent context retrieval (`Iterative Retrieval`) or running a full pre-PR verification loop.

## Progressive-Disclosure Modules
- [Agent Runtime & Sandbox Hardening](agent-runtime-and-sandbox-hardening.md) — Lethal-trifecta threat model, repo config trust boundaries (`CVE-2025-59536`, `CVE-2026-21852` lessons), network-isolated containers, portable path containment, hidden-Unicode sanitization, and process-group kill switches.
- [MCP Dependency & Supply-Chain Review](mcp-dependency-and-supply-chain-review.md) — Static-only inspection of `npx`, `uvx`, `pipx`, and `docker` MCP server selectors (`SAFE`, `MEDIUM`, `HIGH`, `REVIEW`) without executing server commands.
- [Context Efficiency & Verification Loop](context-efficiency-and-verification-loop.md) — 4-phase Iterative Retrieval (`DISPATCH -> EVALUATE -> REFINE -> LOOP`), 6-phase verification loop, and honest target-acceptance reporting.

## Supporting Tooling
- Stdlib-only Static MCP Config Auditor & Hidden-Unicode Scanner: [`scripts/mcp_and_skill_audit.py`](../../scripts/mcp_and_skill_audit.py)
