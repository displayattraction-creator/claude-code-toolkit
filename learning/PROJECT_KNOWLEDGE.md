# Project Knowledge Registry

Verified architectural facts, tool commands, and repository conventions for `claude-code-toolkit`.

- **Architecture & Layout:** Progressive-disclosure skill centered on `SKILL.md`, pre-flight gate `AI_PREFLIGHT_MASTER_PLAN.md`, mandatory planning/learning policy `AI_MANDATORY_PLANNING_AND_LEARNING.md`, 18 numbered security domains (`references/01-...` to `references/18-...`), cross-cutting standards (`references/ui-quality/`, `references/development-workflow/`, `references/seo-visibility/`, `references/app-store-billing/`, `references/api-client-database-security/`, UPA, UIRE, HCUI, ARBIE, LLM Proxy, Verification Discipline, Agent Harness, Security Testing Playbook, Notifications & Moderation, Ads MCP), checklists (`checklists/`), templates (`templates/`), offline catalogs (`data/`), Python 3.9+ stdlib scripts (`scripts/`), and unit tests (`tests/`).
- **Python Dependency Constraint:** Core scripts in `scripts/` MUST remain Python 3.9+ standard-library-only (`argparse`, `json`, `pathlib`, `re`, `subprocess`, `ast`, etc.) with zero third-party packages required for CI or local validation.
- **Primary Verified Commands (PowerShell / Bash):**
  - Full test suite: `python -m unittest discover -s tests -v`
  - Link audit: `python scripts/check_markdown_links.py`
  - Hygiene & symlink check: `python scripts/structure_validator.py .`
  - Unicode & static MCP audit: `python scripts/mcp_and_skill_audit.py . --fail-on-unicode`
  - Secret scanner: `python scripts/secret_scan.py .`
  - Planning & learning validator: `python scripts/validate_planning_and_learning.py`
  - Registry/catalog validators: `engineering_tooling_catalog.py --validate`, `ai_platforms_catalog.py --validate`, `ui_ecosystem_catalog.py --validate`, `public_apis_catalog.py --validate`, `validate_arbie.py`, `validate_hcui.py`, `validate_llm_proxy.py`, `validate_upa.py`, `validate_uire.py`
- **Public Upstream Origin:** `https://github.com/displayattraction-creator/claude-code-toolkit` (`Public`, `Apache-2.0`, CI workflow `.github/workflows/validate.yml` targeting Python `3.9` and `3.12`).
- **Known Scope Limits:** Bundled validators perform static/structural/offline checks; runtime exploits, live Android device profiling, live browser interactions, and live API calls remain external to offline unit tests unless run on explicitly authorized targets.
