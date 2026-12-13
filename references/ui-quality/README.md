# UI Quality & Consistency Standard

A **cross-cutting capability** guiding AI coding agents whenever they create or modify user-facing web or mobile UIs. This standard applies to **user projects**—not to this repository's own documentation structure.

## On-Demand Loading
Load only the files relevant to the detected UI stack and task:
- [AI Mandatory UI Layout, Overflow & Visual Quality Audit Policy](../../AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md) — Inspect rendered buttons, cards, typography, tables, media, and states across Mobile (`320x568`..`430x932`), Tablet (`600x960`..`1024x1366`), and Desktop (`1280x720`..`1920x1080`), compare before/after screenshots, fix root causes without `overflow: hidden` masking, and log findings in `plans/UI_LAYOUT_AUDIT_<TASK_ID>.md`.
- [AI Familiar UI/UX & Zero Learning Curve Policy](../../AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md) — Apply established, intuitive interaction conventions (Google, Apple, WhatsApp, platform HIG/Material) with zero-tutorial clarity (`plans/FAMILIAR_UX_RESEARCH_<TASK_ID>.md`) without copying proprietary branding.
- [AI Strict No-Emoji UI/UX Policy](../../AI_NO_EMOJI_IN_UI_POLICY.md) — Ban emojis across new & legacy UIs (buttons, navs, cards, alerts, Admin/User panels); enforce consistent SVG/icon libraries checked by `python scripts/validate_hcui.py --scan-no-emoji <ui_dir>`.
- [AI Pinterest UI/UX Research Policy](../../AI_PINTEREST_UI_UX_RESEARCH_POLICY.md) — Study ~5–10 Pinterest / Mobbin / Material 3 / Apple HIG design patterns (`plans/UI_UX_RESEARCH_<TASK_ID>.md`) before designing substantial UI screens, reusing existing styles without copying proprietary assets.
- [Mandatory Browser & Responsive Device Testing Policy](browser-and-device-testing-policy.md) — Request Chrome/browser & ADB device permission before UI coding, test continuously across Mobile/Tablet/Desktop viewports & DevTools console/network/a11y while building, and report emulation vs. real device results honestly.
- [Responsive-First Planning](responsive-first-planning.md) — Viewports, breakpoints, grids, navigation, forms, dialogs, tables, and preserving existing layouts.
- [Mandatory UI/UX Planning Rule (ChatGPT)](ui-chatgpt-plan.md) — Pre-implementation ChatGPT multi-device UI/UX blueprint (Mobile, Tablet, Desktop) for apps, websites, and web apps.
- [Design System & Content](design-system-and-content.md) — Central tokens, typography, concise copy, localization/language consistency, and reusable components.
- [Interactions & Notifications](interactions-and-notifications.md) — Shared toasts/notifications, async/loading/disabled states, duplicate-submit prevention, and error handling.
- [Accessibility & UI Testing](accessibility-and-ui-testing.md) — Keyboard/focus/ARIA/contrast, responsive/visual tests, and interaction tests.
- [React, Tailwind v4 & Dashboard A11y](react-tailwind-architecture-and-a11y.md) — Multi-layout routing, RTL logical CSS, i18n message parity, demo-vs-prod auth boundary, and strict JSX a11y rules.
- [QA, E2E Test-Smell Defense & A11y Testing](qa-e2e-and-a11y-testing.md) — Test pyramid, `axe-core` automation bounds (~57% WCAG), JSDOM limits, and static E2E smell checks (`scripts/e2e_smell_check.py`).
- [Autonomous Mobile & Web QA Agents](autonomous-mobile-and-web-qa.md) — Multimodal device targeting (`ARTEMIS`, `Mobilerun`, `Appium`, `Detox`), Logcat/screenshot diagnostics, and strict test-device/account isolation.
- [Performance, Load Testing, Media Processing & Link Auditing](load-performance-visual-and-link-testing.md) — Core Web Vitals CI budgets (`Lighthouse CI`, `web-vitals`, `sitespeed.io`), signed `imgproxy`/`sharp`/`libheif` SSRF & decompression-bomb defense, authorized load testing (`k6`, `Locust`, `Gatling`, `Fortio`, `Vegeta`), crawler/browser-agent isolation (`Scrapy`, `Crawl4AI`, `Browser-Use`), and `lychee`/`OpenTelemetry` scrubbing.
- [Flutter & Android Hang, ANR, Freeze & Memory Remediation](flutter-hang-anr-and-memory-remediation.md) — Extracted DevTools profile/release frame budgets (`<=16.6ms`/`<=8.3ms`), `ApplicationExitInfo`/`ProfilingManager`/`MetricKit` post-mortem recovery, `Choreographer`/RunLoop stall tracing, ring-buffered `SchedulerBinding` monitoring gated by `kDebugMode`, `Isolate.run` offload, `didHaveMemoryPressure` cache trims, cursor pagination, and physical device verification.
- [Repeatable Quality Gate](quality-gate.md) — Stack/route/tool inventory, honest reporting (`NOT TESTED` / `UNAVAILABLE`), and root-cause fixing.

See also: [UI Quality Checklist](../../checklists/ui-quality.md).
