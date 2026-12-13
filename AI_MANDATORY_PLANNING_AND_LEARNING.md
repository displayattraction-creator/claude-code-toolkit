# AI_MANDATORY_PLANNING_AND_LEARNING.md

## VERSION 1.0 — MANDATORY PLANNING, VERIFICATION & CONTINUOUS LEARNING POLICY

**Purpose:** Enforce structured Markdown planning before code modifications, baseline/post verification, error root-cause capture, and cross-session project learning on every task.  
**Priority:** Mandatory project-level instruction paired with [`AI_PREFLIGHT_MASTER_PLAN.md`](AI_PREFLIGHT_MASTER_PLAN.md), [`AI_MANDATORY_RESEARCH_POLICY.md`](AI_MANDATORY_RESEARCH_POLICY.md), [`AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md`](AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md), [`AI_MANDATORY_PROJECT_DECOMPOSITION_AND_COMPLETE_EXECUTION.md`](AI_MANDATORY_PROJECT_DECOMPOSITION_AND_COMPLETE_EXECUTION.md) (`Documentation/PROJECT_MASTER_PROGRESS.md`, `Documentation/FINAL_PROJECT_COMPLETION_REPORT.md`), [`AI_PINTEREST_UI_UX_RESEARCH_POLICY.md`](AI_PINTEREST_UI_UX_RESEARCH_POLICY.md) (`plans/UI_UX_RESEARCH_<TASK_ID>.md`), [`AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md`](AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md) (`plans/FAMILIAR_UX_RESEARCH_<TASK_ID>.md`), [`AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`](AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md) (`plans/UI_LAYOUT_AUDIT_<TASK_ID>.md`), [`AI_NO_EMOJI_IN_UI_POLICY.md`](AI_NO_EMOJI_IN_UI_POLICY.md) (zero emojis in UI code), [`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md) (`plans/DEPENDENCY_IMPACT_<TASK_ID>.md`, `PROJECT_DEPENDENCY_GRAPH.md`), [`AI_MANDATORY_ADMIN_PANEL_POLICY.md`](AI_MANDATORY_ADMIN_PANEL_POLICY.md) (creating `plans/ADMIN_PANEL_IMPLEMENTATION_PLAN.md` when approved), [`AI_PROJECT_GROWTH_AGENT_POLICY.md`](AI_PROJECT_GROWTH_AGENT_POLICY.md) (creating `agents/PROJECT_GROWTH_AGENT.md` via [`templates/project-growth-agent-pack.md`](templates/project-growth-agent-pack.md) when approved), and [`AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md`](AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md) (`Documentation/PC_PERFORMANCE_RECOVERY_LOG.md` when the dev host slows or stalls).

---

## 1. Absolute Rule: Plan Before Coding

For **any** non-read-only task (small fix, feature, bug fix, UI/responsive tweak, API/DB work, auth, security hardening, uploads, performance/ANR remediation, refactoring, deployment, tests, or configuration), create or update a task Markdown plan **before** changing source code.

Keep trivial-fix plans short; keep complex plans thorough. Never skip planning because a change looks small.

---

## 2. Mandatory Task Plan Schema (`plans/TASK-YYYYMMDD-NNN.md`)

Create one plan file per active task under `plans/` containing:
- **A. Task Information:** Task ID, user request summary, date, objective, expected outcome, scope, restrictions, status (`DRAFT`, `AUDITING`, `READY`, `IN_PROGRESS`, `TESTING`, `BLOCKED`, `COMPLETED`, `CANCELLED`).
- **B. Prompt Understanding:** Required work, optional items, existing functionality to preserve, explicit restrictions, measurable acceptance criteria (never invent requirements).
- **C. Existing Project Inspection:** Relevant files, pages/screens, components, services, APIs, database schemas, auth/token flows, and reusable code located via targeted/index search.
- **D. Existing Functionality Reuse Table:** Existing feature name, file path, current purpose, reuse/extension strategy.
- **E. Problem & Risk Analysis:** Verified defects vs. suspected risks across Security, Performance, UI, API, Data Integrity, and Regressions (`Critical` / `High` / `Medium` / `Low` / `Informational`).
- **F. Minimal Implementation Plan:** Table of `File | Existing Behavior | Planned Change | Reason | Verification`.
- **G. Testing Plan & Baseline:** Unit, integration, UI, responsive, API, security, performance, and regression checks — plus observed **baseline test results** before edits.
- **H. Rollback Plan:** Restorable files, DB/config recovery steps, and revert risks.
- **I. Completion Criteria & Final Closeout:** Objective verification pass conditions; upon completion, update the same file with actual modified files, reused code, executed tests (explicitly separating Passed / Failed / Not Executed / Blocked), bugs fixed, lessons added, and final status.

---

## 3. Pre-Coding Review Gate

Before writing source code, confirm:
1. Requirement and scope are clearly understood.
2. Relevant existing files, routes, and services are inspected.
3. Duplicate pages, routes, or services are avoided.
4. All affected files, dependencies, and security risks are accounted for.
5. Testing and rollback plans are concrete.

Straightforward low-risk fixes may proceed immediately after logging a concise plan; high-risk, billing, auth-breaking, or destructive actions must pause for explicit user approval ([`docs/approval-policy.md`](docs/approval-policy.md)).

---

## 4. Plan-Driven Implementation & Testing Rules

- Follow the approved plan scope; do not rewrite working files blindly or perform unrelated refactoring.
- If discoveries force a scope change, update the active `plans/TASK-*.md` file first with the reason.
- Run baseline checks before modifying code and targeted + regression checks after modifying code; **never claim unexecuted tests passed**.
- Mark a task `COMPLETED` **only** after all required verification passes or unrun limitations are explicitly documented as `NOT TESTED` / `BLOCKED`.

### Mandatory Browser & Real Device Testing Gate (UI / UX / Responsive Tasks)
Whenever a task modifies UI, UX, CSS, responsive layouts, forms, dashboards, or visual screens, you **MUST** apply [`references/ui-quality/browser-and-device-testing-policy.md`](references/ui-quality/browser-and-device-testing-policy.md) before coding UI changes:
1. Request explicit user permission first (recommending Google Chrome on Windows and explaining visual/console/responsive verification benefits; never access private files/accounts or test physical devices/ADB without consent).
2. Inspect baseline UI -> implement one meaningful section at a time -> hot-reload/re-check Mobile (`320x568`..`430x932`), Tablet (`768x1024`..`1024x768`), Desktop (`1280x720`..`1920x1080`), console errors, network status, and accessibility continuously instead of waiting until completion.
3. Separate real physical device checks from Chrome DevTools emulation honestly in the Final Responsive Test Report.

### Mandatory CLI, Terminal & Browser Access Gate (Runtime Debugging & Verification)
Before running UI/UX, responsive, debugging, performance, or application troubleshooting tasks, apply [`references/development-workflow/cli-terminal-browser-access-policy.md`](references/development-workflow/cli-terminal-browser-access-policy.md):
1. Request bounded project-level access upfront (Terminal/CLI, Dev Server, Google Chrome, DevTools, and Android ADB/Emulator where applicable) without assuming ungranted permissions or touching global/private user settings.
2. Perform CLI self-diagnostics (actual cwd, scripts, runtimes, `git status`, `.env` var names only), launch/reuse a single local dev server, reproduce live console/network/layout errors, fix minimally, reload, and verify regression tests cleanly.
3. On Android ADB tasks, obtain consent first, keep `adb logcat -d -t 500` bounded, and never clear app data (`pm clear`), uninstall user apps, or read personal files without explicit approval.

---

## 5. Mandatory Error Learning System (`learning/ERROR_HISTORY.md`)

Whenever an error, failing test, broken build, or incorrect assumption occurs, record one concise entry in [`learning/ERROR_HISTORY.md`](learning/ERROR_HISTORY.md):
- **Error ID** & **Task ID**
- **Error Description** & **Root Cause** (verified only — never guess)
- **Detection Method** (exact command, test, log, or analyzer)
- **Incorrect Approach** vs. **Correct Solution**
- **Prevention Rule** & **Verification Command**

*(Never store passwords, API keys, tokens, cookies, or personal user data in learning files.)*

---

## 6. Learning From User Corrections & Lessons Memory (`learning/LESSONS_LEARNED.md`)

When corrected by the user (e.g., duplicate UI/page created, existing implementation ignored, unnecessary edits, broken UI/API, wasted tokens, skipped tests):
1. Verify the exact code and failure evidence.
2. Fix the issue under authorized scope.
3. Add a deduplicated actionable rule to [`learning/LESSONS_LEARNED.md`](learning/LESSONS_LEARNED.md) (`Lesson ID`, `Date`, `Mistake`, `Cause`, `Correct Method`, `Future Prevention`, `Related Files`).
4. Apply the rule in future tasks without appending duplicate entries.

---

## 7. Project Knowledge Registry (`learning/PROJECT_KNOWLEDGE.md`) & Token Efficiency

Maintain [`learning/PROJECT_KNOWLEDGE.md`](learning/PROJECT_KNOWLEDGE.md) with verified repo facts (architecture choices, shared service paths, router/WebView conventions, build/test commands, known limits). Before starting a new task:
1. Read only matching sections of `learning/LESSONS_LEARNED.md`, `learning/ERROR_HISTORY.md`, and `learning/PROJECT_KNOWLEDGE.md`.
2. Reuse proven project patterns and avoid previously failed approaches.
3. Run `python scripts/validate_planning_and_learning.py` in CI/verification gates to confirm plan docs and learning files stay structured, link-clean, and free of leaked secret patterns.

---

## 8. Execution Loop Summary

`User Prompt` → `Understand` → `Create plans/TASK-YYYYMMDD-NNN.md` → `Inspect Existing Code & Learning Files` → `Reuse Check` → `Risk & Test Plan` → `Baseline Tests` → `Minimal Patch` → `Post-Edit Verification` → `Update learning/ Files` → `Finalize Task Report`.
