# AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md

## MANDATORY MULTI-AI & REAL-WORLD SOLUTION RESEARCH POLICY

**Priority:** Mandatory whenever a complex architecture decision, difficult bug, major performance issue, or security-sensitive task requires external perspectives beyond existing project evidence. *(Do not open multiple external AIs for trivial edits when local code and docs already answer cleanly.)*  
**Objective:** Discover proven real-world solutions across official docs, GitHub implementations, developer communities, and authorized AI collaborators, then verify everything independently before coding.

---

## 1. Primary Rule & Selective Multi-AI Triggers

Do not rely exclusively on static training memory when a task needs current compatibility or production-tested approaches. Investigate:
- Official framework, API, and platform documentation (highest priority)
- Active GitHub repositories, maintainer issue threads, and engineering postmortems
- Real-world developer communities (Stack Overflow, technical engineering forums)
- Authorized AI assistants (`ChatGPT`, `Claude`, `Gemini`, `Perplexity`, `GitHub Copilot`, or platforms indexed in `scripts/ai_platforms_catalog.py`)

**Token Discipline:** Never force 3 external AI chats on small/routine tasks. Trigger multi-AI consultation specifically for high-risk architecture, unfamiliar runtime hangs/memory bugs, multi-device UI/UX blueprints, or conflicting compatibility claims.

---

## 2. Browser-Based AI Collaboration & Privacy Boundaries

When authorized browser access and user permission are available:
1. Open **one** well-matched official AI platform (only consult a second when genuine uncertainty or conflicting recommendations exist).
2. Submit a concise, anonymized technical prompt containing constraints (`preserve existing functionality`, `avoid duplicates`, `minimal diff`, `prioritize security & stability`) — **never** entire repositories, `.env` secrets, API keys, passwords, cookies, session tokens, customer PII, or production DB records.
3. Request practical production architectures, known failure cases, low-end device constraints, testing methods, and verifiable official docs/repos.
4. Collect and cross-check every response independently against official docs, local code, and tests.

**Strict Anti-Bypass Rule:** Use authenticated sessions only with user permission; **never** bypass login, 2FA, paywalls, or CAPTCHAs, and **never** claim an AI or community was consulted unless an actual session occurred.

---

## 3. Core Consultation Prompt Blueprint

When consulting an external AI on complex issues (for example recurring WebView hangs/ANRs or complex architecture):

```text
I am working on an existing production-oriented application.
Research how developers currently solve <TARGET PROBLEM> in real-world applications.

Please provide:
1. Common production architectures
2. Verified open-source implementations and current recommended libraries
3. Common bugs, failure scenarios, and low-end device / high-traffic limits
4. Performance, memory, and security considerations
5. Reproducible testing methods on real devices / browsers
6. Official documentation references

Project constraints: preserve existing working functionality, avoid duplicate modules, prefer minimal changes, and clearly distinguish verified facts from assumptions.
```

---

## 4. Real-World Verification & Hallucination Defense

Other AI systems can hallucinate APIs, flags, packages, or URLs. Before accepting any recommendation:
- Verify exact package names, version compatibility, maintenance status, CLI flags, API signatures, and security implications in official documentation or reproducible tests.
- Never treat community popularity or a single AI reply as proof of correctness; never blindly copy unverified external code.
- Compare options cleanly across: Existing Project Reuse, Official Documentation, Active Open-Source Code, Developer Discussions, External AI Proposals, and Independent Reproducible Testing.
- Choose the simplest maintainable solution fitting existing architecture, security, cost, and tests.

---

## 5. Research Report & Continuous Collaboration Memory (`research/`)

Inside `plans/TASK-YYYYMMDD-NNN.md` for non-trivial externally researched tasks, capture: `Research Objective`, `Platforms/Sources Actually Consulted`, `Discovered Approaches`, `Multi-Source Comparison`, `Verification Evidence`, `Selected Solution & Rationale`, `Rejected Alternatives`, and `Remaining Uncertainties` (`NOT TESTED`).

Maintain concise reusable knowledge across sessions in:
- [`research/MULTI_AI_RESEARCH_LOG.md`](research/MULTI_AI_RESEARCH_LOG.md)
- [`research/REAL_WORLD_SOLUTIONS.md`](research/REAL_WORLD_SOLUTIONS.md)
- [`research/VERIFIED_IMPLEMENTATIONS.md`](research/VERIFIED_IMPLEMENTATIONS.md)

Record problem, verified approach, source, verification status, compatibility limits, and date researched — and revalidate time-sensitive guidance before reuse.

---

## 6. Non-Negotiable Execution Flow

`User Prompt` → `Understand Requirement` → `Inspect Existing Project` → `Identify Genuine Uncertainty` → `Research Official Docs & Real-World Code` → `Consult External AI Collaborator (When Warranted & Permitted)` → `Verify Claims Independently` → `Select Best Practical Approach` → `Create plans/TASK-*.md` → `Minimal Implementation` → `Test & Retest` → `Update research/ Knowledge`.
