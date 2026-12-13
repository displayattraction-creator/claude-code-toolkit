# UI/UX Research Plan Template (`plans/UI_UX_RESEARCH_<TASK_ID>.md`)

Create this plan before coding substantial UI/UX changes under [`AI_PINTEREST_UI_UX_RESEARCH_POLICY.md`](../AI_PINTEREST_UI_UX_RESEARCH_POLICY.md). Record **only** references actually opened and inspected (`NOT TESTED` if browser access was unavailable or blocked).

## 1. User Requirement & Existing Screen Audit
- **Task ID:** `TASK-YYYYMMDD-NNN`
- **Goal:** `<new screen / redesign / responsive fix>`
- **Existing Design System, Pages & Components to Reuse:** `<tokens, buttons, app bar, central BrowserPage, nav shell>`
- **Unchanged Screens to Preserve:** `<existing working routes>`

## 2. Pinterest & Design Platform Research
- **Search Keywords Used:** `<e.g., modern mobile browser dark dashboard UI>`
- **Actually Inspected References:**
  - `<Title / Pattern Observed>` — `<URL actually opened, or 'Blocked / Offline fallback used'>`
- **Other Consulted Sources (Optional):** `<Material 3 / Apple HIG / Mobbin / Google Fonts>`

## 3. Synthesized Original Design Direction
- **Layout & Navigation Hierarchy:** `<structure adapted to existing app>`
- **Color Palette & Contrast:** `<semantic tokens compatible with existing theme; dark/light compliance>`
- **Typography Scale:** `<headings, body, caption, readable contrast>`
- **Responsive Breakpoints:** Mobile (`320px–430px`), Tablet (`768px–1024px`), Desktop (`1280px–1920px`)
- **Accessibility & States:** `<44px+ touch targets, keyboard focus, loading/empty/error states>`

## 4. Implementation & Browser Verification Plan
- **Components Reused:** `<shared primitives>`
- **Files to Modify:** `<minimal scoped paths>`
- **Verification Loop:** Confirm browser permission -> live hot-reload inspection per section -> multi-viewport + console check -> record real results vs. emulation honestly.
