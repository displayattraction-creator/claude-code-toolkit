# AI_PINTEREST_UI_UX_RESEARCH_POLICY.md

## AI PINTEREST UI/UX RESEARCH & DESIGN INTELLIGENCE POLICY

**Priority:** Mandatory whenever a task introduces a meaningful UI, UX flow, screen, page, dashboard, website, mobile app, component redesign, or visual overhaul (proportionate fewer checks for tiny styling tweaks).  
**Mission:** Study proven real-world UI/UX patterns on Pinterest and authoritative design platforms *before* implementing UI — synthesizing original, accessible, responsive designs grounded in existing project code rather than copying designs or relying on imagination alone.

---

## 1. Visual Research Sources & Proportionality

- **Primary Visual Inspiration:** [Pinterest](https://www.pinterest.com/) (search domain keywords such as modern dashboard UI, mobile browser UI, e-commerce product cards, auth/settings flows, adaptive bottom bars, dark/light themes, loading/empty states). Explore ~**5–10 quality references** for substantial new screens; inspect fewer for targeted section tweaks.
- **Complementary Design Sources & Official Specs:** Pair Pinterest with Dribbble, Behance, Mobbin, Awwwards, Figma Community, **Material Design 3 (`m3.material.io`)**, **Apple Human Interface Guidelines**, and **Google Fonts** (see [`references/autonomous-research-browser-intelligence/research-directory.md`](references/autonomous-research-browser-intelligence/research-directory.md)). Prefer official platform HIG/Material specs for native navigation, touch targets, and accessibility.

---

## 2. Holistic UI/UX Pattern Study (Beyond Colors)

Evaluate every inspected reference across:
- Visual hierarchy, layout grids, margins/padding, and typography scale
- Semantic color tokens & WCAG contrast ratios (both dark and light themes)
- Component ergonomics: cards, buttons, inputs, bottom navigation/sidebars, search bars
- Interactive states: loading skeletons, empty states, error states, dialogs, and subtle purposeful motion
- Responsive adaptation across mobile, tablet, and desktop breakpoints

**Copyright & Anti-Copying Rule:** Treat Pinterest strictly as **pattern inspiration**. Never clone an entire interface verbatim or extract copyrighted logos, brand artwork, or photos without verified commercial licensing.

---

## 3. Existing Codebase Inspection & Research Plan (`plans/UI_UX_RESEARCH_[TASK_ID].md`)

Before designing or modifying UI code:
1. Inspect existing directories, pages, themes/tokens, shared UI components, and central navigation routes ([`references/development-workflow/reuse-first-and-navigation-architecture.md`](references/development-workflow/reuse-first-and-navigation-architecture.md)) so working styles/components are reused and small scope requests do not trigger unwanted full-app redesigns.
2. Create `plans/UI_UX_RESEARCH_[TASK_ID].md` using [`templates/ui-ux-research-plan.md`](templates/ui-ux-research-plan.md) recording: requirement, existing screen audit, Pinterest keywords, **actually inspected reference URLs only** (never fabricate unvisited links), layout/color/typography direction, responsive/a11y notes, components to reuse/modify, and verification plan.
3. Combine with responsive ChatGPT architecture planning (`ui-chatgpt-plan.md`) when building multi-device UIs.

---

## 4. Authorized Browser Access, Visual Testing & Closeout Report

- Obtain explicit user permission before using Chrome/browser (`references/ui-quality/browser-and-device-testing-policy.md`). If Pinterest requires login, let the user sign in directly; **never** ask for passwords/cookies/tokens or bypass CAPTCHAs/rate limits. If blocked or unavailable, record the limitation cleanly and fall back to accessible sources (`NOT TESTED` for unvisited platforms).
- After implementing UI incrementally using the existing dev workflow, open the live page in Chrome/emulator, compare against the research plan across Mobile/Tablet/Desktop viewports, test interactive controls/forms/navigation + console errors, fix verified defects, and never claim unexecuted device tests.
- Report concisely: Pinterest queries run, references actually inspected, chosen patterns, components reused vs. changed, responsive/functional results, and remaining limitations.
