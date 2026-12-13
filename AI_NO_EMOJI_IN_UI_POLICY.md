# AI_NO_EMOJI_IN_UI_POLICY.md

## AI STRICT NO-EMOJI UI/UX POLICY

**Priority:** Mandatory for every User Panel, Admin Panel, Dashboard, Website, Mobile App, and component library — including auditing and cleaning existing screens, not just new views.  
**Core Rule:** Never place emojis or decorative emoji-style Unicode pictographs anywhere in the rendered user interface. Always use consistent SVG icons, an approved icon library, licensed illustrations, or CSS/native UI elements.

---

## 1. Zero-Tolerance UI Scope (New & Legacy Screens)

Emojis and emoji-style pictographs are strictly prohibited inside UI code, strings, and templates across:
- Buttons, menus, navigation bars, sidebars, bottom tabs, tooltips, and badges
- Headings, card titles, statistics widgets, charts, labels, placeholders, and input fields
- Dialogs, alerts, toast notifications, loading screens, empty states, and error/success messages
- Onboarding screens, settings pages, user profiles, User Panels, and Admin Panels (desktop and mobile)

**Audit Existing UI Too:** Whenever touching an existing screen or layout, inspect existing UI files in scope for legacy emojis and replace them with real icons/SVGs using consistent design tokens. Do **not** strip legitimate non-English text (`Devanagari`, `Arabic`, `CJK`, accented characters); target only emojis and decorative pictographs.

---

## 2. Approved Visual Alternatives & Icon Standards

1. **Inspect Before Adding:** Check installed dependencies and existing shared icon wrappers first — reuse the project's existing icon system (`Lucide Icons`, `Material Symbols`, `Material Icons`, `Font Awesome`, `Phosphor Icons`, `Heroicons`, `Bootstrap Icons`, `Cupertino Icons`) without mixing unrelated icon families or installing duplicate icon libraries.
2. **Clean SVG & Illustrations:** Use crisp scalable SVGs with consistent stroke thickness, sizing, alignment, and light/dark theme tokens, plus original or properly licensed illustrations/images ([`references/human-centered-ui-engineer/color-science-and-icon-pipeline.md`](references/human-centered-ui-engineer/color-science-and-icon-pipeline.md)).
3. **CSS & Native Primitives:** Use styled badges, status dots, progress bars, and platform-native components instead of Unicode symbols, pseudo-icon text (`✓`, `★`, `🚀`), or emoji decorations.

---

## 3. Accessibility & Automated Pre-Completion Check

- Provide explicit accessible labels (`aria-label` / `Semantics` / `tooltip`) on icon-only buttons.
- Meet accessible contrast and `44px+` mobile touch targets; never rely on color alone to convey state.
- **Automated Audit Gate:** Before marking any UI task complete, run static emoji scanning across modified UI files (`python scripts/validate_hcui.py --scan-no-emoji <ui_dir>` for web/Flutter/mobile code), inspect rendered desktop & mobile views, verify empty/error/card states, replace any discovered emoji with a matching icon/SVG, and re-run UI tests cleanly.
