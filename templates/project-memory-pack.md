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
