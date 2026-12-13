# QA, E2E Test-Smell Defense, A11y & Performance Testing

Testing strategy and static quality guardrails distilled from `Playwright` (`Apache-2.0`), `Cypress`/`Vitest`/`Jest`/`ESLint`/`Storybook`/`Detox`/`Midscene` (`MIT`), `Lighthouse`/`Appium` (`Apache-2.0`), `axe-core` (`MPL-2.0`), and `E2E Test Smell Analyzer` concepts.

## 1. Balanced Verification Pyramid
1. **Static & Lint (`ESLint`, `tsc`, `scripts/e2e_smell_check.py`):** Catch type bugs, accessibility mistakes, and flaky test smells before execution.
2. **Unit & Component (`Vitest`, `Jest`, `Storybook`):** Fast isolated logic and component interaction tests.
3. **Browser E2E & Visual AI (`Playwright`, `Cypress`, `Midscene`):** Test real user journeys (`goto`, accessible roles/labels, assertions). For vision-driven E2E (`Midscene`), bound screenshot frequency and never feed production secrets into test prompts.
4. **Accessibility & Performance (`axe-core`, `Lighthouse`, `k6`):**
   - **Critical A11y Limit:** Automated `axe-core` rules detect **~57% of WCAG issues** on average and return `"incomplete"` items needing manual verification; JSDOM cannot compute `color-contrast`, so run `axe-core` + keyboard navigation in a real browser.
   - **Load & Mobile:** `Detox` (`MIT`) / `Appium` (`Apache-2.0`) for React Native/mobile E2E; `k6` (`AGPL-3.0`) strictly against authorized local/staging targets.
5. **Observability (`Sentry`, `Bugsnag`):** Note `Sentry` uses the **FSL (Non-OSI)** license; `Bugsnag JS` SDK is `MIT`. Strip PII/tokens in `beforeSend` hooks.

## 2. Eliminating E2E Test Smells (Static Pre-Check)
Avoid brittle, flaky tests by blocking these common E2E anti-patterns (checked offline via `python scripts/e2e_smell_check.py <tests_dir>`):
- **Hardcoded Sleeps (`waitForTimeout(3000)` / `cy.wait(2000)` / `sleep`):** Replace with web-first auto-waiting assertions (`await expect(locator).toBeVisible()`).
- **Hardcoded Absolute URLs (`http://localhost:3000/...`, `https://staging...`):** Configure `baseURL` and use relative paths (`/login`).
- **Absolute XPaths (`/html/body/div[2]/...`):** Prefer semantic `getByRole`, `getByLabel`, or `data-testid` locators.
- **Focused Tests (`.only(`):** Never leave `test.only` / `it.only` / `describe.only` committed.
- **Conditional Control Flow, Duplicate Asserts & Empty Tests:** Keep tests linear, deterministic, and single-purpose; use `expect(promise).rejects.toThrow()` rather than manual `try/catch` blocks.
