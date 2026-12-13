# Agent Runtime & Sandbox Hardening

Harden every boundary where an AI agent turns untrusted text (repos, PRs, PDFs, tool outputs, memory) into shell, filesystem, credential, or network side effects.

## 1. The Lethal Trifecta & Repo Trust Boundaries
- **Lethal Trifecta:** Private data + untrusted external content + external network communication inside one runtime turns indirect prompt injection into exfiltration.
- **Project-Config Execution Risks:** Lessons from Claude Code disclosures (`CVE-2025-59536`, `CVE-2026-21852`): repo-controlled `.claude/` hooks, `.mcp.json` (`enableAllProjectMcpServers`), and `ANTHROPIC_BASE_URL` overrides are executable trust boundaries—never auto-trust unreviewed repositories.

## 2. Identity, Sandboxing & Least Agency
- **Separate Agent Identities:** Give autonomous workflows dedicated bot accounts and short-lived, repo-scoped tokens—never personal email, personal Slack, or org-wide PATs.
- **Isolated Execution:** Run untrusted repo audits or attachment-heavy pipelines inside containers/VMs with `cap_drop: ["ALL"]`, `no-new-privileges: true`, non-root UID, and `internal: true` / `--network=none` by default (allowlist only required model/registry egress and block LAN/link-local/cloud metadata ranges).
- **Deny Sensitive Paths by Default:** Block reads/writes to `~/.ssh/**`, `~/.aws/**`, `**/.env*`, and unapproved shell-piping (`curl * | bash`, `ssh`, `scp`, `nc`) in harness permission rules.

## 3. Action-Boundary Validation & Portable Path Containment
Validate immediately before every side effect, even if an upstream prompt or schema validated earlier:
- **Identifier Allowlists:** Restrict agent/session IDs to `^[A-Za-z0-9_][A-Za-z0-9_-]*$` with a bounded max length (e.g., `<= 64`), and pass CLI identifiers via `argv` arrays (`shell=False`) after `--`.
- **Portable Workspace Containment:** Before resolving paths against `workspace.resolve(strict=True)`:
  1. Normalize `\` to `/` and reject absolute paths or `..` segments.
  2. Reject Windows-unsafe components on **all** platforms: reserved device names (`CON`, `PRN`, `AUX`, `NUL`, `COM1..9`, `LPT1..9`, with or without extensions), trailing `.` or spaces, and `:` (drive prefixes or NTFS alternate data streams).
  3. Verify `candidate.resolve()` stays inside `workspace.resolve()` (`is_relative_to`) and guard sensitive writes against symlink races.
- **Redirect & SSRF Hygiene:** Block private/link-local IPs, strip credentials on cross-origin redirects, and require HTTPS with cert verification before attaching auth headers.

## 4. Sanitization, Memory Hygiene & Kill Switches
- **Invisible Unicode & Hidden Directives:** Scan skills, rules, and docs for zero-width/bidi control characters (`U+200B..U+200D`, `U+2060`, `U+FEFF`, `U+202A..U+202E`, `U+2066..U+2069`) and hidden HTML/script blocks using `python scripts/mcp_and_skill_audit.py <path>`.
- **Narrow Persistent Memory:** Never store secrets in memory files (`CLAUDE.md` / `MEMORY.md`), isolate project memory from global memory, and avoid shared persistent memory for workflows ingesting untrusted internet content.
- **Process-Group Kill & Dead-Man Switch:** Terminate the full process group (`taskkill /T /F` on Windows, `os.killpg` on POSIX), not only the parent PID, and pair unattended loops with heartbeat watchdogs and structured tool/approval audit logs.
