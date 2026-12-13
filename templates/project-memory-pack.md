# Persistent Project Memory Pack Template

Maintain selective, low-overhead Markdown memory files in long-running software repositories so new AI sessions can resume immediately without re-reading the entire codebase or conversation transcript. Exclude secrets, `.env` values, and bulky raw logs.

## Recommended File Inventory
| File | What to Record | When to Update |
| :--- | :--- | :--- |
| `PROJECT_INDEX.md` | Folder map, key entrypoints, verified build/test/lint commands (never invented). | When modules, entrypoints, or build scripts change. |
| `ARCHITECTURE.md` | Routing model, auth boundary, centralized browser/API/storage services. | When system boundaries or core shared services change. |
| `COMPONENT_REGISTRY.md` | Canonical reusable pages, screens, UI primitives, providers, controllers, and API clients. | When adding or extending a shared component/service. |
| `DECISIONS.md` | Settled technical tradeoffs, chosen patterns, and why rejected alternatives failed. | When making non-trivial architectural or license decisions. |
| `KNOWN_ISSUES.md` | Confirmed bugs, root cause file/method, reproduction conditions, and workaround/fix status. | When triaging crashes, ANRs, test flakiness, or blockers. |
| `plans/TASK-YYYYMMDD-NNN.md` | Task objective, reuse table, risk/testing/rollback plan, and verified closeout status. | Created before code changes and finalized after tests pass. |
| `learning/ERROR_HISTORY.md` | Root-cause error log (`ERR-NNN`: cause, detection, fix, prevention rule). | Whenever a failure, regression, or wrong assumption occurs. |
| `learning/LESSONS_LEARNED.md` | Deduplicated actionable prevention lessons from corrections and audits. | Whenever user feedback or verification reveals a repeatable lesson. |
| `learning/PROJECT_KNOWLEDGE.md` | Verified architecture facts, build/test commands, and scope limits. | Whenever confirmed repo knowledge changes. |
| `research/RESEARCH_INDEX.md` | Topic index of completed technical investigations and conclusions. | When a non-trivial technical lookup finishes. |
| `research/TECHNICAL_DECISIONS.md` | Multi-option engineering comparisons with verified tradeoffs. | When choosing libraries, protocols, or architecture. |
| `research/VERIFIED_SOURCES.md` | Official docs/repos actually consulted, scope dates, and `NOT TESTED` limits. | Whenever external documentation informs a design. |
| `research/MULTI_AI_RESEARCH_LOG.md` | Authorized external AI consultations, questions, and unverified boundaries. | Only when an external AI consultation actually occurs. |
| `research/REAL_WORLD_SOLUTIONS.md` | Proven production patterns verified against docs/tests. | When adopting real-world engineering solutions. |
| `research/VERIFIED_IMPLEMENTATIONS.md` | Locally validated implementations, compatibility notes, and check commands. | Whenever implementations pass verification. |
| `TASKS.md` | Active task, done/pending checkpoints, and next target file/test for resume. | At each phase boundary and task handoff. |
| `CHANGELOG.md` | Concise chronological summary of changes, modified files, reused code, and tests run. | Upon completing verified tasks. |

## Concise Checkpoint Entry Schema (for `TASKS.md` / `CHANGELOG.md`)
```markdown
### [YYYY-MM-DD] <Short Task Title>
- **What Changed:** <concise 1-2 sentence summary>
- **Files Modified:** `<path1>`, `<path2>`
- **Existing Code Reused:** <reused page, service, component, or helper>
- **Verification Executed:** `<targeted command>` -> `<PASS / FAIL / NOT TESTED>`
- **Remaining Issues / Next Inspect:** <blockers, unmeasured checks, or next file/test>
```
