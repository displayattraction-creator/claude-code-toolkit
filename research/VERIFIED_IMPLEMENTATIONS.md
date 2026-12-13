# Verified Implementations Registry

Confirmed implementation patterns, compatibility notes, and local verification commands validated inside this repository.

| Impl ID | Component / Pattern | Verified Location | Compatibility / Constraints | Verification Method (`2026-12-14`) |
| :--- | :--- | :--- | :--- | :--- |
| `VI-001` | Offline Pre-Flight, Research, Planning & Learning Validator | [`scripts/validate_planning_and_learning.py`](../scripts/validate_planning_and_learning.py) | Python `3.9+` stdlib only; rejects missing policy/memory docs, bad `TASK-YYYYMMDD-NNN.md` headers/status, and secret patterns. | `tests/test_planning_and_learning.py` + CI `.github/workflows/validate.yml` |
| `VI-002` | Redacted Local Secret & Unicode/MCP Audits | [`scripts/secret_scan.py`](../scripts/secret_scan.py), [`scripts/mcp_and_skill_audit.py`](../scripts/mcp_and_skill_audit.py) | Python `3.9+` stdlib only; static read-only inspection (never executes `.mcp.json` servers). | `tests/test_secret_scan.py`, `tests/test_mcp_and_skill_audit.py` |
| `VI-003` | Categorized Offline AI Consultation Directory | [`scripts/ai_platforms_catalog.py`](../scripts/ai_platforms_catalog.py), [`data/ai-platforms-catalog.json`](../data/ai-platforms-catalog.json) | `118` official HTTPS URLs across `12` groups; enforces zero tracking params/secrets; live reachability stays `NOT_TESTED`. | `tests/test_ai_platforms_catalog.py` |
