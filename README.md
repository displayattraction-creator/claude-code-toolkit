# AI Security Engineer

[![Validate](https://github.com/displayattraction-creator/claude-code-toolkit/actions/workflows/validate.yml/badge.svg)](https://github.com/displayattraction-creator/claude-code-toolkit/actions/workflows/validate.yml)

**AI Security Engineer** is an open-source, modular skill and Python 3.9+ offline toolkit that enables AI coding agents to act as both **Software Developer** and **Autonomous Application Security Engineer**.

## What Problem It Solves
Generic AI coding prompts either flood context windows with irrelevant checklists, miss authorization/business-logic flaws, or perform unsafe commands without approval. **AI Security Engineer** solves this with progressive-disclosure reference modules, stdlib-only offline inspection/validation scripts, strict approval gates, and a universal `"Setup this repository."` workflow.

## Main Features
- **Mandatory Pre-Flight, Complete Page-by-Page Decomposition, Dependency/Impact Trace, Research-First, Multi-AI & Familiar/Pinterest UI/UX Research, Live Layout & Overflow Audit, Strict No-Emoji UI, Admin & Growth Evaluation, Host Hang Recovery, and Continuous Learning Gates ([`AI_PREFLIGHT_MASTER_PLAN.md`](AI_PREFLIGHT_MASTER_PLAN.md), [`AI_MANDATORY_PROJECT_DECOMPOSITION_AND_COMPLETE_EXECUTION.md`](AI_MANDATORY_PROJECT_DECOMPOSITION_AND_COMPLETE_EXECUTION.md), [`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md), [`AI_MANDATORY_RESEARCH_POLICY.md`](AI_MANDATORY_RESEARCH_POLICY.md), [`AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md`](AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md), [`AI_PINTEREST_UI_UX_RESEARCH_POLICY.md`](AI_PINTEREST_UI_UX_RESEARCH_POLICY.md), [`AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md`](AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md), [`AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`](AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md), [`AI_NO_EMOJI_IN_UI_POLICY.md`](AI_NO_EMOJI_IN_UI_POLICY.md), [`AI_MANDATORY_PLANNING_AND_LEARNING.md`](AI_MANDATORY_PLANNING_AND_LEARNING.md), [`AI_MANDATORY_ADMIN_PANEL_POLICY.md`](AI_MANDATORY_ADMIN_PANEL_POLICY.md), [`AI_PROJECT_GROWTH_AGENT_POLICY.md`](AI_PROJECT_GROWTH_AGENT_POLICY.md), [`AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md`](AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md)):** Prevents blind coding, half-built pages, partial fixes, confusing UX, broken layouts, and UI emojis on any task by enforcing `Understand -> Decompose Modules/Pages (PROJECT_MASTER_PROGRESS.md) -> Trace Full Dependencies (PROJECT_DEPENDENCY_GRAPH.md) -> Research-First, Multi-AI, Familiar UX & Pinterest UI/UX Evidence -> Admin Panel & Project Growth Agent Evaluation -> Task Plan (plans/TASK-YYYYMMDD-NNN.md) -> Reuse-First Check -> Targeted Domain Audits -> Live 320px-1920px Overflow/Screenshot, No-Emoji UI & Connected E2E Verification -> Final Completion Report -> Error & Lesson Capture -> 13-Point Report`, validated via `scripts/validate_planning_and_learning.py`, `scripts/ui_quality_gate.py`, and `scripts/validate_hcui.py --scan-no-emoji`.
- **18 Modular Security Domains (46 Categories):** Progressive-disclosure references covering backend, database, Firebase, API (BOLA/IDOR, BFLA), auth, RBAC/ABAC, payment/wallet, frontend, Android, iOS, file upload, server/cloud, supply chain, privacy, AI security, sessions/tokens, business logic, and infrastructure ([references/README.md](references/README.md)).
- **Cross-Cutting Engineering Capabilities:**
  - **Universal Future Project Setup (`"Setup this repository."`):** Read-only discovery and non-destructive setup via [scripts/setup_repository.py](scripts/setup_repository.py) and [docs/future-project-setup.md](docs/future-project-setup.md).
  - **Universal Self-Learning & Capability Engine:** Static capability catalog ([data/agent-capability-registry.json](data/agent-capability-registry.json)) and draft-to-validated playbook registry ([scripts/skill_playbook_registry.py](scripts/skill_playbook_registry.py)).
  - **Universal API, Client, Token & Database Security:** Trust boundaries, two-identity BOLA/IDOR checks, and DB/Firebase rules guidance ([references/api-client-database-security/README.md](references/api-client-database-security/README.md)).
  - **Universal App Store & Billing Integration:** Store/provider compatibility registry ([scripts/billing_provider_registry.py](scripts/billing_provider_registry.py)) and separate-account least-privilege setup.
  - **UI Quality & Search Visibility:** Offline UI inventory ([scripts/ui_quality_gate.py](scripts/ui_quality_gate.py)) and conservative static SEO audit ([scripts/seo_audit.py](scripts/seo_audit.py)).
- **Safe Tool Orchestration:** `scripts/run_scanners.py` defaults to non-executing `--inventory` and `--dry-run`, enforces explicit target/scope gates, and redacts secret patterns.

## Supported Coding Agents & Environments
| Agent | Placement Status | Workspace Path | Global Path |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | `SUPPORTED` | `.agents/skills/ai-security-engineer/` | `~/.gemini/config/skills/ai-security-engineer/` |
| **OpenAI Codex** | `SUPPORTED` | `.agents/skills/ai-security-engineer/` | `$HOME/.agents/skills/ai-security-engineer/` |
| **Claude Code** | `SUPPORTED` | `.claude/skills/ai-security-engineer/` | `~/.claude/skills/ai-security-engineer/` |
| **Cursor** | `NOT VERIFIED` | `NOT VERIFIED` | Check local Cursor Rules/Skills settings |

Requires **Python 3.9+** (standard library only for all bundled scripts). See [docs/installation.md](docs/installation.md) for full details.

## Download & Installation

> For step-by-step instructions across Windows, macOS, Linux, Google Antigravity, OpenAI Codex, Claude Code, and all helper scripts, see the **[Complete Setup Guide](docs/SETUP_GUIDE.md)**.

1. **Clone via Git:**
   ```bash
   git clone https://github.com/displayattraction-creator/claude-code-toolkit.git
   ```
   Or download the ZIP archive directly from `https://github.com/displayattraction-creator/claude-code-toolkit` (**Code -> Download ZIP**).
2. Copy the entire `ai-security-engineer/` folder (preserving `SKILL.md` and sibling directories) into your coding agent's skill directory above.
3. Start a new agent session so the skill is discovered.

## Quick Start & Example Usage
### 1. Set Up Any Future Repository
Open a project folder in your compatible AI coding agent and say:
> **`"Setup this repository."`**

Or run the local inspector directly (read-only):
```bash
python scripts/setup_repository.py --root /path/to/your-project --mode inspect --json
```

### 2. Example Security Workflow (Dry-Run & Hygiene Check)
```bash
# Detect stack, frameworks, databases, and installed CLI scanners (read-only)
python scripts/detect_stack.py /path/to/your-project

# Validate structure, .gitignore coverage, and exposed secret files (read-only)
python scripts/structure_validator.py /path/to/your-project

# List safe scanner inventory without executing active scans
python scripts/run_scanners.py --inventory
```
Then load only matching modules under `references/` and generate findings using [templates/security-report.md](templates/security-report.md).

## Running Tests & Local Validation
No third-party dependencies are required:
```bash
python -m unittest discover -s tests -v
python scripts/check_markdown_links.py
python scripts/structure_validator.py .
python scripts/agent_capability_registry.py --validate
python scripts/billing_provider_registry.py --validate
python scripts/skill_playbook_registry.py --validate
python scripts/validate_llm_proxy.py
python scripts/public_apis_catalog.py --validate
python scripts/ui_ecosystem_catalog.py --validate
python scripts/engineering_tooling_catalog.py --validate
python scripts/ai_platforms_catalog.py --validate
python scripts/validate_planning_and_learning.py
python scripts/mcp_and_skill_audit.py . --fail-on-unicode
```

## Supported Technologies & Known Limitations
- **Technologies Covered:** Python, JavaScript/TypeScript (React, Next.js, Express), FastAPI, Firebase, PostgreSQL, mobile (Android/iOS), billing/app stores, and static HTML/sitemap/robots SEO checks.
- **Limitations:**
  - Bundled scripts perform local static/config inspection only; live scanner execution (`semgrep`, `gitleaks`, `trivy`, etc.), live provider APIs, live emulators, and dynamic runtime tests depend on host tools and explicit user approval.
  - Coverage is not a guarantee that all vulnerabilities will be detected; static findings do not prove exploitation, and sitemap/metadata checks do not prove search indexing.
  - Hosted GitHub Actions (`ubuntu-latest`, Python 3.9/3.12) is configured in [.github/workflows/validate.yml](.github/workflows/validate.yml) and runs once pushed to GitHub.

## Reporting Bugs, Contributing & Security
- **Bug Reports & Feature Requests:** Use [.github/ISSUE_TEMPLATE/bug_report.yml](.github/ISSUE_TEMPLATE/bug_report.yml) and [.github/ISSUE_TEMPLATE/feature_request.yml](.github/ISSUE_TEMPLATE/feature_request.yml).
- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md), [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md), and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- **Security Policy:** Do not open public issues for security vulnerabilities—follow [SECURITY.md](SECURITY.md) and [docs/approval-policy.md](docs/approval-policy.md).
- **Sharing:** Ready-to-use launch notes are available in [docs/launch-announcement.md](docs/launch-announcement.md).

## License & Maintainer
- **Maintainer:** Display Attraction (`@displayattraction-creator`) — `displayattraction@gmail.com`
- **Repository:** [github.com/displayattraction-creator/claude-code-toolkit](https://github.com/displayattraction-creator/claude-code-toolkit)
- **License:** Licensed under the [Apache License 2.0](LICENSE).

## Cross-Cutting Product Architecture
- **[Universal Product Architect (UPA)](references/universal-product-architect/README.md)** — Cross-platform product classification, UI/UX page/screen specification, folder/database/hosting architecture, and 22-section blueprint generator ([templates/project-blueprint.md](templates/project-blueprint.md)).
- **[UI Reliability Engineer (UIRE)](references/ui-reliability-engineer/README.md)** — Interaction state machine, double-click & idempotency protection, granular loading, API race conditions, form/auth/OTP protection, upload/payment reliability, and accessibility ([templates/reliability-audit.md](templates/reliability-audit.md)).
- **[Human-Centered UI & Design System Engineer (HCUI)](references/human-centered-ui-engineer/README.md)** — User psychology, familiar patterns, strict gradient policy, OKLCH/semantic color tokens, React/shadcn/Base-vs-Radix composition, WCAG 2.2 accessibility, offline UI ecosystem discovery (`scripts/ui_ecosystem_catalog.py`), and developer design rationale ([templates/design-system-template.md](templates/design-system-template.md)).
- **[Autonomous Research & Browser Intelligence Engineer (ARBIE)](references/autonomous-research-browser-intelligence/README.md)** — Always-active research evaluation, project mode detection, licensed image discovery, 12-category external AI browser consultation (`scripts/ai_platforms_catalog.py`), and token optimization ([templates/asset-manifest-template.json](templates/asset-manifest-template.json)).
- **[LLM Proxy, Multi-Provider Routing & Gateway Engineering](references/llm-proxy-gateway/README.md)** — Multi-provider LLM proxy architecture, tiered routing, 3-layer rate limiting, SSE/thinking/tool translation security, AST import-boundary checks, and remote CLI gateway hardening ([templates/llm-gateway-architecture.md](templates/llm-gateway-architecture.md)).
- **[Public APIs & MCP Servers Discovery](references/public-apis-discovery/README.md)** — Sanitized offline-queryable directory of community public REST APIs and MCP servers (`scripts/public_apis_catalog.py`), paired with transport/credential/MCP vetting rules.
- **[Security Verification Discipline & Evidence Hygiene](references/security-verification-discipline/README.md)** — 7-Question triage gate, false-positive elimination rules (`Body-Diff`, `OOB-or-It-Didn't-Happen`, `Pre-Severity`), HAR/PII redaction, and stdlib redacted secret scanner ([scripts/secret_scan.py](scripts/secret_scan.py)).
- **[Agent Harness Hardening, MCP Review & Context Loop](references/agent-harness-security/README.md)** — Agent runtime sandboxing, portable workspace containment, static MCP dependency pin auditing (`SAFE`/`MEDIUM`/`HIGH`/`REVIEW`), hidden-Unicode defense ([scripts/mcp_and_skill_audit.py](scripts/mcp_and_skill_audit.py)), and 6-phase verification loops.
- **[Security Testing, Fuzzing & OWASP Pipeline Playbook](references/security-testing-playbook/README.md)** — SDLC-mapped security, secret-scanning/push-protection, fuzzing, mobile, QA, color, icon, notification, moderation, and E2EE tooling catalog ([scripts/engineering_tooling_catalog.py](scripts/engineering_tooling_catalog.py)) plus static JS/TS E2E test-smell detector ([scripts/e2e_smell_check.py](scripts/e2e_smell_check.py)).
- **[Notifications, Text Moderation & E2EE Messaging](references/notifications-and-moderation/README.md)** — Push/VAPID/FCM security, lock-screen PII hygiene, layered media/text moderation (`ALLOW`/`REVIEW`/`BLOCK`), and modern E2EE protocol selection (`libsodium`, `MLS`, `matrix-rust-sdk` vs deprecated `libolm`).
- **[Ads, Paid Media & Marketing Analytics MCP Security](references/ads-and-marketing-mcp/README.md)** — Read-first/paused-by-default ad-spend protection, OAuth 2.1 PKCE isolation, Conversions PII hygiene, and verified Ads/GA4 MCP & SDK catalog.
