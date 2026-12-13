# Project Data Flow & Dependencies Architecture

Canonical trace of how authoritative state, validation, and documentation flow across `claude-code-toolkit` (and how downstream target applications should avoid partial updates under [`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](../AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md)).

## 1. Repository Validation Data Flow
```text
Authoritative Docs & Catalogs (SKILL.md, AI_*.md, data/*.json, references/**/*.md)
  │
  ├─► Schema & Policy Validators (scripts/validate_planning_and_learning.py, *_catalog.py, validate_*.py)
  ├─► Security & Hygiene Scanners (scripts/secret_scan.py, mcp_and_skill_audit.py, structure_validator.py)
  ├─► Link Integrity Audit (scripts/check_markdown_links.py across all *.md files)
  │
  ▼
Offline unittest Suite (tests/test_*.py) ──► GitHub Actions (.github/workflows/validate.yml on Python 3.9 & 3.12)
```

## 2. Synchronized Update Contracts Within This Toolkit
Whenever a new module, script, template, or policy is added or renamed:
1. Update the module/policy source of truth and its directory index (`references/<domain>/README.md` or `references/README.md`).
2. Update `SKILL.md` / `README.md` / `DEVELOPMENT_LOG.md` summaries where counts or entrypoints are referenced.
3. Update `scripts/validate_planning_and_learning.py` (or the matching domain validator script) + `tests/test_*.py` assertions.
4. Confirm `.github/workflows/validate.yml` runs the updated validator cleanly on CI.
5. Re-run `python -m unittest discover -s tests -v`, `check_markdown_links.py`, and `structure_validator.py .` so all downstream links and counts stay synchronized.
