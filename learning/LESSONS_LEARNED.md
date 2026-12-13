# Lessons Learned Registry

Short, actionable rules extracted from real tool verification and user feedback to prevent repeated mistakes.

---

## LESSON-001 — Verify Exact Root `LICENSE` Files Before Assigning OSI Status
- **Date:** 2026-12-14
- **Mistake:** Guessing repo licenses from README badges or outdated memory (e.g., `Sentry` FSL, `WebPageTest` PolyForm Shield, `Arjun` AGPL-3.0, `libheif` LGPL-3.0 `COPYING`, modern `JSLint` Unlicense).
- **Cause:** README badges omit commercial clauses, model-weight vs. code splits, or re-licensing updates.
- **Correct Method:** Read the actual root `LICENSE` / `COPYING` / `LICENSE.md` / `LICENSE-BSL.txt` text before classifying permissiveness.
- **Future Prevention:** Keep `osi_permissive: false` unless permissive OSI terms are directly observed in the license file.
- **Related Files:** `scripts/engineering_tooling_catalog.py`, `tests/test_engineering_tooling_catalog.py`

---

## LESSON-002 — Extract Actionable Knowledge Directly Into `.md` Guides (No Bare Link Dumps)
- **Date:** 2026-12-14
- **Mistake:** Leaving `.md` plans as thin lists of external URLs instead of capturing concrete APIs, diagnostics patterns, and security rules in Markdown.
- **Cause:** Summarizing repository lists instead of distilling their reusable engineering implementation details.
- **Correct Method:** Extract architecture rules, lifecycle invariants (`kDebugMode`, `ApplicationExitInfo`, single-controller `WebViewController`, `Isolate.run`), and verification checklists directly into self-contained `.md` modules.
- **Future Prevention:** Audit new Markdown docs to ensure every referenced concept includes concrete implementation and verification rules independent of external links.
- **Related Files:** `references/ui-quality/flutter-hang-anr-and-memory-remediation.md`, `references/development-workflow/reuse-first-and-navigation-architecture.md`

---

## LESSON-003 — Multi-Account GitHub Push Requires Per-Repo Credential Scoping
- **Date:** 2026-12-14
- **Mistake:** Attempting `git push` with global cached GitHub credentials belonging to a different account (`403 Permission denied`).
- **Cause:** Windows Git Credential Manager defaults to host-level `https://github.com` credential caching.
- **Correct Method:** Configure `credential.useHttpPath = true` and repo-scoped `credential.username` locally, authenticate via official `git credential-manager github login --username <user> --browser`, and confirm push against `git ls-remote origin`.
- **Future Prevention:** Verify `git remote -v` and `git credential-manager github list` before pushing to a different owner namespace.
- **Related Files:** `AI_PREFLIGHT_MASTER_PLAN.md`, `AI_MANDATORY_PLANNING_AND_LEARNING.md`
