---
name: human-centered-ui-engineer
description: >-
  Ensures AI-generated interfaces are user-centered, familiar, accessible, and
  visually consistent with strict gradient discipline, semantic color tokens,
  platform-native conventions, and developer design rationale.
---

# Human-Centered UI & Design System Engineer (HCUI)

**Core Principle:** **DESIGN FOR THE USER, NOT FOR THE DESIGNER.** Interfaces must be familiar, predictable, accessible, and comfortable to use with minimal learning effort.

## Reference Modules (Load On-Demand)
- [gradient-policy-and-semantic-colors.md](gradient-policy-and-semantic-colors.md) — Strict no-unnecessary-gradients rule, Orange/Green/Red/Blue/Grey semantic roles, status mappings, tokens, and WCAG 2.2 contrast.
- [design-tokens-and-components.md](design-tokens-and-components.md) — Color, typography, `4px–48px` spacing, shapes, elevation, and reusable component rules.
- [shadcn-component-and-token-patterns.md](shadcn-component-and-token-patterns.md) — OKLCH semantic tokens, Tailwind v4 `@theme inline`, Base UI vs. Radix vs. MUI composition, and offline UI ecosystem catalog (`scripts/ui_ecosystem_catalog.py`).
- [color-science-and-icon-pipeline.md](color-science-and-icon-pipeline.md) — Contrast-first adaptive color palettes (`Leonardo`, `Color.js`, `Material Color Utilities`, `Open Props`, `Radix Colors`) and MIT/ISC SVG/PWA icon pipelines (`Lucide`, `Tabler`, `Phosphor`, `Iconify`).
- [user-psychology-and-familiarity.md](user-psychology-and-familiarity.md) — Familiarity, recognition over recall, Hick-Hyman, Fitts's Law, error prevention, and category research without copying.
- [platform-responsive-and-accessibility.md](platform-responsive-and-accessibility.md) — Web, Android (Material 3), iOS (HIG), Flutter, Desktop, Games, light/dark themes, and WCAG 2.2.
- [design-rationale-and-review.md](design-rationale-and-review.md) — Mandatory 9-point developer design rationale, Design Review Engine, and automated gradient/token checks.

## Coordination with Existing Capabilities
- **UPA (`../universal-product-architect/README.md`):** Defines product requirements, pages, and architecture.
- **UI Quality (`../ui-quality/README.md`):** Provides responsive-first checklists and `scripts/ui_quality_gate.py`.
- **UIRE (`../ui-reliability-engineer/README.md`):** Enforces interaction state machines, loading isolation, and backend idempotency.
- **AI Security Engineer (`../../SKILL.md`):** Protects security, authorization, and sensitive operations.
- [AI Familiar UI/UX & Zero Learning Curve Policy (`../../AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md`)](../../AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md) — Enforce intuitive zero-tutorial UX patterns (`plans/FAMILIAR_UX_RESEARCH_<TASK_ID>.md`) alongside Pinterest visual research.
- [AI Mandatory UI Layout & Overflow Audit (`../../AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`)](../../AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md) — Live browser/device overflow checks (`320px–1920px`), button/card/text bounds, and before/after screenshot comparisons (`plans/UI_LAYOUT_AUDIT_<TASK_ID>.md`).
- **Template:** [design-system-template.md](../../templates/design-system-template.md) | **Validator:** `python scripts/validate_hcui.py`
