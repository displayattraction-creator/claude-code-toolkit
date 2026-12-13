# AI_MANDATORY_RESEARCH_POLICY.md

## MANDATORY RESEARCH-FIRST ENGINEERING POLICY

**Priority:** Mandatory before implementation on every non-trivial development task.  
**Mission:** Research before implementation. Verify before deciding. Plan before coding. Test before completing.

---

## 1. Absolute Rule: Never Code Without Proportional Research

Whenever a feature request, bug fix, UI/responsive adjustment, API integration, DB migration, auth/security hardening, upload pipeline, performance optimization, refactoring, deployment, or test task arrives, execute proportionate research **before** modifying source code. Trivial changes need only a concise targeted verification; skip unrelated tangents.

---

## 2. Five Research Phases

### Phase 1 — Understand the User's Requirement
Define: exact request, root problem, expected behavior, explicit restrictions, existing features to preserve, security/performance criteria, target platforms, and measurable acceptance criteria (never invent unrequested requirements).

### Phase 2 — Existing Project Research (Primary Source of Truth)
Search targeted symbols and indexes inside the repository first (architecture, screens, components, services, APIs, DB schemas, auth/token flows, design system, responsive breakpoints, security controls, tests, dependencies, prior decisions, known issues). Never assume functionality is missing without checking code.

### Phase 3 — Previous Knowledge Check
Read only task-relevant sections of `PROJECT_INDEX.md`, `ARCHITECTURE.md`, `DECISIONS.md`, `COMPONENT_REGISTRY.md`, `KNOWN_ISSUES.md`, `learning/LESSONS_LEARNED.md`, `research/`, and prior `plans/TASK-*.md`. Reuse verified findings when valid; revalidate whenever dependency versions, architectures, or constraints changed, or when previous fixes failed.

### Phase 4 — External Technical Research (When Local Evidence Is Insufficient)
Consult authoritative sources in strict priority order:
1. Official platform/vendor documentation
2. Official framework/library documentation
3. Official API contracts/specs
4. Official GitHub repositories and release notes
5. Maintainer discussions/issue trackers
6. Reputable engineering references

Verify implementation method, version compatibility, security & performance impact, limitations, common pitfalls, test strategies, migration steps, and maintenance status. Never trust unverified snippets or add dependencies blindly.

### Phase 5 — Evidence-Based Solution Comparison
When multiple options exist, evaluate functionality, compatibility, security, performance, maintainability, code reuse, dependency weight, stability/license terms, testability, and cost. Prefer improving existing implementations over introducing complex new dependencies.

---

## 3. Specialized Domain Checklists (Load Matching Scope Only)
- **UI / UX & Responsive:** Existing tokens, breakpoints, viewports, orientation, typography scaling, `44px+` touch targets, overflow, a11y, navigation adaptation, live browser verification.
- **API, Security & Auth:** Endpoint contracts, server-side AuthN/AuthZ, OWASP risks (BOLA/IDOR, injection, XSS, CSRF, SSRF), rate limits, secrets, secure storage.
- **Performance & App Stability:** CPU, RAM, network latency, DB query efficiency, caching, image/video resizing, background isolates, ANR/crash avoidance.
- **Database & File Uploads:** Schema/indexes, transactions, migrations, backups, magic-byte file signatures, MIME + filename sanitization, malware scan, upload access controls & cleanup.

---

## 4. Evidence Discipline & Token Efficiency

- Retain sources, consulted versions/dates, verified facts, and explicit uncertainties (`NOT TESTED` / `UNAVAILABLE`). Never fabricate docs, package capabilities, compatibility claims, or test results.
- Keep research token-efficient: search symbols/line ranges, avoid dumping full webpages or repeating identical searches, summarize actionable facts cleanly in `research/`, and reuse existing project context.

---

## 5. Research Report Gate & Research Memory (`research/`)

Before implementation on non-trivial work, include inside the task plan (`plans/TASK-YYYYMMDD-NNN.md`): Research Summary, Existing Findings, Reusable Implementations, Consulted Sources, Alternatives Compared, Selected Approach + Rationale, Risks, Uncertainties, and Testing Strategy.

If reliable docs are missing or access is blocked, document the limitation, inspect existing code, run safe minimal checks, and never present assumptions as verified facts.

After completing implementation, compare live outcomes against expectations and update:
- [`research/RESEARCH_INDEX.md`](research/RESEARCH_INDEX.md) — Topics & verified conclusions index
- [`research/TECHNICAL_DECISIONS.md`](research/TECHNICAL_DECISIONS.md) — Cross-task architecture & tooling evaluations
- [`research/VERIFIED_SOURCES.md`](research/VERIFIED_SOURCES.md) — Actually consulted documentation, dates, versions, and scope notes
- [`AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md`](AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md) + `research/MULTI_AI_RESEARCH_LOG.md`, `REAL_WORLD_SOLUTIONS.md`, and `VERIFIED_IMPLEMENTATIONS.md` — Selective multi-AI collaboration, anti-hallucination verification, and community comparison records

---

## 6. Final Execution Flow

`User Prompt` → `Understand Requirement` → `Inspect Existing Project` → `Review Prior Knowledge` → `Conduct Targeted Research` → `Verify Evidence` → `Compare Solutions` → `Prepare plans/TASK-*.md` → `Baseline Tests` → `Minimal Patch` → `Verify Results` → `Update research/ & learning/`.
