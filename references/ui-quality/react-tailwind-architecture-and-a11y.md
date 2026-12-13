# React, Tailwind v4 Dashboard Architecture & A11y Invariants

Architectural, internationalization, and accessibility guardrails distilled from production React/Next.js dashboard and landing-page templates (`TailAdmin`, `shadcn-admin`, `shadcn-dashboard-landing-template`, `launch-ui`, `magicui`, `material-ui` — MIT License).

## 1. Dashboard & Multi-Layout Routing Architecture
- **Single route registry & layout separation:** Keep routes mapped cleanly to explicit layout shells (`AppLayout` with sidebar/header, `AuthLayout` for sign-in/reset, and chrome-free status/error pages like `404`/`500`/`503`).
- **Feature-colocated data & schemas:** Colocate page-specific types, React Hook Form + Zod validation schemas, and mock/table columns inside the feature module while keeping shared UI primitives flat and barrel-free.
- **Demo vs. Production Auth Boundary:** Template `/signin` / `/signup` forms are client-side UI shells only—never ship client-only route checks or mock auth state into production without real server-side session verification (see Domain `05`/`06` and `references/api-client-database-security/`).

## 2. Internationalization (i18n) & RTL Readiness
- Ensure every new user-facing string (routes, sidebar labels, validation errors, empty states) is added across **all** configured locale message files (`src/messages/*.json`) rather than leaving hardcoded English strings.
- Use CSS logical utilities (`ms-*`, `me-*`, `ps-*`, `pe-*`, `inset-s-*`, `border-s`, `text-start`, `text-end`) and `rtl:` icon flips so RTL locales (`ar`, `he`, `ur`) render cleanly without layout clipping.

## 3. Strict JSX Accessibility (a11y) & Code-Quality Invariants
Enforce these rules statically (e.g., Biome/Ultracite, ESLint `jsx-a11y`, and `scripts/validate_hcui.py --scan-tokens`):
- Never set `aria-hidden="true"` on focusable elements, never use `accessKey`, and never use positive integers (`tabIndex={1}`) for `tabIndex`.
- Give every `<button>` an explicit `type` (`"button"`, `"submit"`, `"reset"`), every `<iframe>` a `title`, and every SVG icon either `aria-hidden="true"` (decorative) or a `<title>`/accessible label.
- Pair click handlers on non-native interactive elements with keyboard handlers (`onKeyDown`/`onKeyUp`) and native semantic roles—or better, use native `<button>` / `<a>`.
- Never place `"image"`, `"picture"`, or `"photo"` boilerplate inside `alt` text; describe the actual visual content or use `alt=""` for decorative images.
- Verify responsive behavior across **Desktop (`1280x800`)**, **Tablet (`768x1024`)**, and **Mobile (`390x844`)** with zero horizontal overflow.
