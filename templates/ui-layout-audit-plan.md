# UI Layout, Overflow & Visual Quality Audit Plan (`plans/UI_LAYOUT_AUDIT_<TASK_ID>.md`)

Create and maintain this audit report whenever building, redesigning, or fixing user interfaces under [`AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`](../AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md). Never mark a UI task complete solely because code compiles.

## 1. Pages & Components Inspected
- **Task ID:** `TASK-YYYYMMDD-NNN`
- **Target URL / App Build:** `<local URL or emulator build>`
- **Pages / Routes Audited:** `<Admin Dashboard, User Profile, Checkout, Settings, ...>`
- **Reusable Components Audited:** `<buttons, cards, tables, modals, bottom nav, sidebar>`

## 2. Screen Sizes & Environments Tested
- **Mobile Viewports (`320x568`, `360x800`, `375x812`, `390x844`, `412x915`, `430x932`):** `<PASS / FAIL / NOT TESTED>`
- **Tablet Viewports (`600x960`, `768x1024`, `820x1180`, `1024x1366`):** `<PASS / FAIL / NOT TESTED>`
- **Desktop Viewports (`1280x720`, `1366x768`, `1440x900`, `1920x1080`):** `<PASS / FAIL / NOT TESTED>`
- **Environment Truth Tag:** `<Chrome DevTools Emulation / Playwright / Physical Android Device / NOT TESTED>`

## 3. Overflow, Clipping, Visual & State Findings
- **Button Quality Findings:** `<text wrapping, clipping, alignment, spacing, loading/disabled states>`
- **Card, Grid & Container Findings:** `<spillover, image bounds, consistent height, dynamic long strings>`
- **Typography, Media & Table Findings:** `<contrast, unbroken words, localization Hindi/English, aspect ratio, responsive tables/charts>`
- **Interaction States Tested:** `<Default, Hover, Focus, Active, Pressed, Disabled, Loading, Error, Empty, Validation>`
- **Before / After Screenshot Comparison:** `<Visual spacing, alignment, font consistency diff observed or NOT CAPTURED>`

## 4. Defects Discovered, Fixes Applied & Regression Results
| Severity (`Critical`/`High`/`Medium`/`Low`) | Defect Location | Root Cause | Minimal Responsive Fix | Connected & Regression Result |
| :--- | :--- | :--- | :--- | :--- |
| `<High>` | `<component/page>` | `<fixed width / missing min-width: 0 / z-index>` | `<responsive constraint / wrap>` | `<PASS / Remaining issue>` |

- **Remaining Issues / Unexecuted Checks:** `<none or explicit NOT TESTED / BLOCKED items>`
