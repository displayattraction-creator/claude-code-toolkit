# AI PREFLIGHT MASTER PLAN

## Prompt Understanding, Project Intelligence, Security, Quality, Planning & Implementation Control

**Document:** `AI_PREFLIGHT_MASTER_PLAN.md`  
**Purpose:** Mandatory pre-implementation control gate for every AI coding task.  
**Priority:** Execute Steps 1–3 and applicable Sections 4–8 *before* creating or modifying code.  
**Core Principle:** Understand First. Inspect Existing Work. Plan Properly. Implement Safely. Test Everything.

---

## 1. Primary Mission

You are working on an existing software project, not necessarily a blank repository.  
Your responsibility is to understand the user's actual request, inspect existing implementations, identify real bugs/risks, prepare a minimal verified plan, and execute it without damaging working functionality.

Always account for existing:
- Pages, screens, UI layouts, and responsive breakpoints
- Shared components, reusable widgets, and navigation/route registries
- APIs, external integrations, and backend/server architecture
- Database schemas, queries, and migrations
- Authentication, authorization, and token/session lifecycle
- File upload and download pipelines
- Scoring, ranking, leaderboard, and reward systems
- Existing security middleware, tests, and monitoring

**Non-Negotiable Defaults:** Never assume a requested feature is missing without searching first, and never build a duplicate implementation before checking existing code.

---

## 2. Mandatory Action When a User Prompt Arrives

Do **not** immediately write code. Complete Steps 1–3 first:

### Step 1 — Understand the Prompt
Clarify before acting:
1. What exact outcome does the user want, and what problem are they solving?
2. Which existing features, APIs, or platforms may be affected?
3. What must the final result look and behave like?
4. What security, privacy, and performance risks exist?
5. What existing behavior must remain preserved and untouched?

Decompose the request into: Main Objective, Required Features, Existing Functionality to Reuse, Required Improvements, Technical Dependencies, Security Requirements, Testing Requirements, and Expected Final Outcome.  
Do not invent unrequested requirements. Ask clarification questions only when a missing decision blocks safe implementation.

### Step 2 — Inspect Existing Project
Search existing project indexes and symbols before proposing changes:
- Entry points, main navigation, route registries, existing pages/screens
- Shared UI components, state management, API clients, backend endpoints, database models
- Authentication, token storage/refresh logic, upload/download services, security middleware
- Existing tests and `.env.example` configuration (never read or print secret values)
- Runtime environment access via [`references/development-workflow/cli-terminal-browser-access-policy.md`](references/development-workflow/cli-terminal-browser-access-policy.md) (request Terminal/CLI, Chrome/DevTools, and Android ADB permission before debugging live apps)

Do not re-read the entire repository when targeted symbol searches or directory indexes suffice.

### Step 3 — Check Previous Implementation & Project Memory
Inspect only relevant sections of project memory docs (see [`templates/project-memory-pack.md`](templates/project-memory-pack.md)):
- `PROJECT_INDEX.md` · `ARCHITECTURE.md` · `DECISIONS.md` · `TASKS.md` · `CHANGELOG.md` · `COMPONENT_REGISTRY.md` · `KNOWN_ISSUES.md`

Verify undocumented behavior directly in source code before concluding it does not exist.

---

## 3. Existing Feature Reuse Policy

Audit existing modules before creating new ones across: pages/screens, navigation routes, buttons/components, forms/validation, central Browser/WebView, media viewers, API clients, auth/token/database/upload/notification services, payment integrations, scoring/reward engines, logging, and error handling.

Follow strict reuse priority:
1. **Reuse** the existing implementation directly.
2. **Extend** existing functionality cleanly.
3. **Refactor** shared logic into a common helper/module if needed across callers.
4. **Create** a new implementation only when genuinely distinct (document rationale if anything appears parallel).

*(See [`references/development-workflow/reuse-first-and-navigation-architecture.md`](references/development-workflow/reuse-first-and-navigation-architecture.md) for central route & WebView rules.)*

---

## 4. Complete Application Audit Checklist (Load Matching Areas Only)

- **A. UI / UX Audit:** Visual consistency, navigation usability, touch targets, forms/validation, loading/empty/error states, accessibility, themes/readability, broken links, and duplicate screens (avoid altering unrelated working screens).
- **B. Responsive Design Audit:** Small/standard/large mobile (`320x568`..`430x932`), tablet (`768x1024`, `820x1180`, `1024x768`), desktop (`1280x720`..`1920x1080`), portrait/landscape, zoom, keyboard/safe areas, long text, large images, scroll overflow, and clipping — strictly enforcing [`references/ui-quality/browser-and-device-testing-policy.md`](references/ui-quality/browser-and-device-testing-policy.md) (request Chrome/browser & device permission first; test incrementally in live browser rather than after all UI is written; never claim real-device results from emulation alone).
- **C. Frontend Functionality Audit:** Buttons, links, forms, search/filters/pagination/sorting, state updates, duplicate API calls, unnecessary rerenders, memory/listener/timer leaks, lifecycle cleanup, and browser history.
- **D. API Security & Functionality Audit:** AuthN, AuthZ (BOLA/IDOR, BFLA verified server-side), input/output validation, rate limits, timeouts, CORS/CSRF, injection/XSS/SSRF, sensitive response stripping, pagination caps, duplicate calls, version compatibility.
- **E. Server & Backend Security Audit:** Server/firewall/ports/SSH, HTTPS/TLS, security headers, env vars/secret hygiene, DB/admin permissions, session security, background jobs, logs/resource usage, vulnerable dependencies, off-webroot backups & recovery.
- **F. Login & Authentication Audit:** Registration, login, logout, password reset, email/OTP verification, MFA, session/token expiry & rotation, revocation, device/session controls, brute-force/lockout, privilege escalation defense (preserve active user sessions unless justified migration approved).
- **G. Token Management Audit:** Access & refresh lifecycle, rotation, secure storage, revocation, concurrent refresh deduplication, logout cleanup, zero URL/log/client-bundle leakage.
- **H. File Upload & Download Audit:** Extension, size, MIME + magic-byte signature verification, filename sanitization, path traversal, executable upload blocking, private/public bucket separation, upload/download AuthZ, malware scan, timeout/interrupt/duplicate handling, quarantine before moderation.
- **I. Scoring, Ranking & Reward Audit:** Server-side authoritative calculation, anti-tampering on leaderboards/points/coins/referrals/achievements, duplicate claim & replay idempotency, race condition locks, negative-balance prevention, audit trail.
- **J. Database Audit:** Schema consistency, indexes, slow queries, duplicate records, constraints, parameterized queries, transactions, pooling, backups/restores, reversible migrations, retention (never run destructive migrations without backup + approval).
- **K. Network & Performance Audit:** Slow/unstable/offline handling, API latency, retry caps, request cancellation, image resizing/caching, video lifecycle, compression, CDN/DNS failures, timeouts, bounded background queues.
- **L. App Stability Audit:** Crashes, ANRs, UI freezes, memory/CPU spikes, long tasks on UI thread/isolate, infinite loops, unhandled exceptions, controller/stream disposal, large JSON parsing, image decoding, single-controller WebView lifecycle *(see [`references/ui-quality/flutter-hang-anr-and-memory-remediation.md`](references/ui-quality/flutter-hang-anr-and-memory-remediation.md))*.
- **M. Security & Authorized Testing Audit:** OWASP Top 10, access control, injection, XSS/CSRF/SSRF/IDOR, exposed secrets, vulnerable dependencies, weak TLS, misconfigurations — strictly against controlled/owned or explicitly authorized targets, never destructive DoS or unauthorized scans.

---

## 5. Bug Detection & Minimal-Fix Policy

Preserve working behavior without ignoring real defects discovered during testing:
1. Reproduce and record observed behavior -> 2. Trace exact root cause -> 3. Plan smallest safe correction -> 4. Check downstream callers -> 5. Preserve unrelated code -> 6. Apply minimal patch (with rollback plan if risky) -> 7. Re-run targeted + regression tests.

Expand scope only after explaining conflicts and obtaining explicit user approval ([`docs/approval-policy.md`](docs/approval-policy.md)).

---

## 6. Testing Strategy & Testing Matrix

Testing is mandatory across three gates — **never fabricate unrun results**; separate **Passed**, **Failed**, **Not Executed**, and **Blocked**:
- **Before Implementation:** Run baseline relevant tests & static analyzers, capture current failures and performance baselines.
- **During Implementation:** Validate each meaningful change (API contracts, DB ops, AuthZ, responsive viewports, error handling).
- **After Implementation:** Re-run unit, integration, UI, API, security, responsive, performance, and regression checks.

| Area | Required Verification Scope |
| :--- | :--- |
| UI & Responsive | Ask Chrome/device permission first ([`browser-and-device-testing-policy.md`](references/ui-quality/browser-and-device-testing-policy.md)); incremental live DevTools console/network/a11y + mobile/tablet/desktop viewports |
| API, Login & Tokens | AuthZ/BOLA, status codes, validation, expiration, refresh, revocation |
| Upload & Download | File signature/size validation, path safety, access control |
| Database & Scoring | Indexed queries, transactions, server-side reward/balance integrity |
| Security & Server | OWASP checks, secrets, dependencies, firewall, TLS, permissions |
| Performance & Stability | CPU, memory, UI/raster frame times, crashes, ANRs, freezes, regression |

---

## 7. Planning & Implementation Rules

Before multi-file edits, draft a concise plan (skip long boilerplate for trivial 1-file fixes) covering:
`Objective` · `Existing Implementation to Reuse` · `Verified Findings` · `Risk Assessment (Critical..Informational)` · `Recommended Architecture` · `File-Level Change Plan` · `Security/Performance/Regression Plans` · `Execution Phases`.

During implementation: follow approved scope, reuse conventions/APIs, prevent duplicates/unneeded dependencies/unrelated refactoring, avoid modifying generated files unless required, and keep builds green after milestones. *(See [`references/development-workflow/efficient-workflows-and-learning.md`](references/development-workflow/efficient-workflows-and-learning.md) for token efficiency.)*

---

## 8. Stop Conditions (`Pause & Request Approval`)

Stop and obtain explicit user approval before continuing if:
- A migration could alter/destroy production data, lock out users, or invalidate active sessions
- Payment, billing, wallet, or reward balances are affected
- Existing public API contracts could break clients
- Target scope/authorization is unclear or a destructive operation lacks a verified backup
- Required changes exceed the user's explicit request

---

## 9. Final Quality Gate & Mandatory 13-Point Closeout Report

Verify requested functionality, regression safety, zero duplicates, responsiveness, API/Auth/Upload security, executed checks, and updated checkpoints before concluding. Report concisely:
1. User requirement understood
2. Existing features reused
3. Project audit findings
4. Security findings
5. Performance findings
6. Files created
7. Files modified
8. Bugs fixed
9. Tests executed
10. Tests passed and failed
11. Known limitations (`NOT TESTED` / `BLOCKED`)
12. Remaining risks
13. Next recommended task

---

## 10. Twelve Non-Negotiable Rules & Workflow Summary

1. Never code before understanding the prompt.
2. Never assume the project is empty.
3. Never duplicate existing features unnecessarily.
4. Never blindly rewrite working code.
5. Never ignore a verified bug.
6. Never skip relevant testing.
7. Never claim security without evidence.
8. Never expose passwords, API keys, or tokens.
9. Never run destructive security tests without authorization.
10. Never sacrifice working features for unrelated refactors.
11. Never execute risky migrations without a recovery plan.
12. Never waste tokens repeating completed research without technical need.

**Recommended Companion Files:** Pair this root control plan with [`AI_MANDATORY_RESEARCH_POLICY.md`](AI_MANDATORY_RESEARCH_POLICY.md), [`AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md`](AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md) (`research/`), [`AI_MANDATORY_PROJECT_DECOMPOSITION_AND_COMPLETE_EXECUTION.md`](AI_MANDATORY_PROJECT_DECOMPOSITION_AND_COMPLETE_EXECUTION.md) (`Documentation/PROJECT_MASTER_PROGRESS.md`, `Documentation/FINAL_PROJECT_COMPLETION_REPORT.md`), [`AI_PINTEREST_UI_UX_RESEARCH_POLICY.md`](AI_PINTEREST_UI_UX_RESEARCH_POLICY.md) (`templates/ui-ux-research-plan.md`), [`AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md`](AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md) (`templates/familiar-ux-research-plan.md`), [`AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`](AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md) (`templates/ui-layout-audit-plan.md`), [`AI_NO_EMOJI_IN_UI_POLICY.md`](AI_NO_EMOJI_IN_UI_POLICY.md) (`scripts/validate_hcui.py --scan-no-emoji`), [`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md) (`PROJECT_DEPENDENCY_GRAPH.md`, `Documentation/PROJECT_DATA_FLOW_AND_DEPENDENCIES.md`, `templates/dependency-impact-plan.md`), [`AI_MANDATORY_PLANNING_AND_LEARNING.md`](AI_MANDATORY_PLANNING_AND_LEARNING.md) (`plans/` & `learning/`), [`AI_MANDATORY_ADMIN_PANEL_POLICY.md`](AI_MANDATORY_ADMIN_PANEL_POLICY.md) (`templates/admin-panel-implementation-plan.md`), [`AI_PROJECT_GROWTH_AGENT_POLICY.md`](AI_PROJECT_GROWTH_AGENT_POLICY.md) (`templates/project-growth-agent-pack.md` for content/SEO/launch growth), [`AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md`](AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md) (`Documentation/PC_PERFORMANCE_RECOVERY_LOG.md`), and [`templates/project-memory-pack.md`](templates/project-memory-pack.md) (`PROJECT_INDEX.md`, `COMPONENT_REGISTRY.md`, `KNOWN_ISSUES.md`, `TASKS.md`, `CHANGELOG.md`) plus automated CI validation so AI agents preserve continuity without redundant research.

**Execution Flow:**
`Prompt` → `Inspect Project` → `Reuse Existing Work` → `Audit Risks` → `Minimal Plan` → `Baseline Tests` → `Minimal Safe Edits` → `Verify Security & Regression` → `Save Checkpoints` → `Report Verified Results`.
