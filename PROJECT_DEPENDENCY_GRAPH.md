# Project Dependency Graph

Canonical map of `claude-code-toolkit` components, cross-cutting policies, offline catalogs, validators, tests, and CI workflows. Consult targeted edges here before scanning the full repository.

## 1. Control & Governance Root Policies -> Validators -> CI
- [`SKILL.md`](SKILL.md) (Master entrypoint)
  -> [`AI_PREFLIGHT_MASTER_PLAN.md`](AI_PREFLIGHT_MASTER_PLAN.md)
  -> [`AI_MANDATORY_RESEARCH_POLICY.md`](AI_MANDATORY_RESEARCH_POLICY.md) (`research/*.md`)
  -> [`AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md`](AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md) (`research/MULTI_AI_RESEARCH_LOG.md`)
  -> [`AI_PINTEREST_UI_UX_RESEARCH_POLICY.md`](AI_PINTEREST_UI_UX_RESEARCH_POLICY.md) (`templates/ui-ux-research-plan.md`)
  -> [`AI_MANDATORY_PLANNING_AND_LEARNING.md`](AI_MANDATORY_PLANNING_AND_LEARNING.md) (`plans/*.md`, `learning/*.md`)
  -> [`AI_MANDATORY_ADMIN_PANEL_POLICY.md`](AI_MANDATORY_ADMIN_PANEL_POLICY.md) (`templates/admin-panel-implementation-plan.md`)
  -> [`AI_PROJECT_GROWTH_AGENT_POLICY.md`](AI_PROJECT_GROWTH_AGENT_POLICY.md) (`templates/project-growth-agent-pack.md`)
  -> [`AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md`](AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md) (`Documentation/PC_PERFORMANCE_RECOVERY_LOG.md`)
  -> [`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md) (`Documentation/PROJECT_DATA_FLOW_AND_DEPENDENCIES.md`, `templates/dependency-impact-plan.md`)
  -> Enforced by [`scripts/validate_planning_and_learning.py`](scripts/validate_planning_and_learning.py) & [`tests/test_planning_and_learning.py`](tests/test_planning_and_learning.py) -> [`.github/workflows/validate.yml`](.github/workflows/validate.yml).

## 2. Offline Data Catalogs -> CLI Validators -> Unit Tests
- `data/engineering-tooling-catalog.json` <-> `scripts/engineering_tooling_catalog.py` <-> `tests/test_engineering_tooling_catalog.py`
- `data/ai-platforms-catalog.json` <-> `scripts/ai_platforms_catalog.py` <-> `tests/test_ai_platforms_catalog.py`
- `data/ui-ecosystem-catalog.json` <-> `scripts/ui_ecosystem_catalog.py` <-> `tests/test_ui_ecosystem_catalog.py`
- `data/public-apis-catalog.json` <-> `scripts/public_apis_catalog.py` <-> `tests/test_public_apis_catalog.py`
- `data/llm-provider-catalog.json` <-> `scripts/validate_llm_proxy.py` <-> `tests/test_llm_proxy_gateway.py`
- `data/billing-provider-registry.json` <-> `scripts/billing_provider_registry.py` <-> `tests/test_billing_provider_registry.py`
- `data/agent-capability-registry.json` <-> `scripts/agent_capability_registry.py` <-> `tests/test_agent_capability_registry.py`
- `data/skill-playbooks.json` <-> `scripts/skill_playbook_registry.py` <-> `tests/test_skill_playbook_registry.py`

## 3. Repository & Security Scanners -> Reference Playbooks
- `scripts/detect_stack.py` + `scripts/provider_registry.py` -> `references/01-...` to `references/18-...`
- `scripts/setup_repository.py` -> `references/development-workflow/universal-project-setup.md` + `docs/future-project-setup.md`
- `scripts/secret_scan.py` -> `references/security-verification-discipline/`
- `scripts/mcp_and_skill_audit.py` -> `references/agent-harness-security/`
- `scripts/e2e_smell_check.py` -> `references/ui-quality/qa-e2e-and-a11y-testing.md`
- `scripts/structure_validator.py` + `scripts/check_markdown_links.py` -> all `*.md` and repository files
