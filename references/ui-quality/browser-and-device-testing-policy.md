# Mandatory Browser & Responsive Device Testing Policy

> **Activation:** Mandatory before implementation on **every UI/UX, responsive design, screen/page, dashboard, website, layout, CSS, navigation, form, mobile/desktop compatibility, or visual bug-fix task**. Pure backend/CLI tasks with zero UI impact are exempt.

---

## 1. Request Browser Testing Permission First (Never Assume Permission)

Before starting visual implementation, explain *why* live browser verification matters and ask the user explicitly using this message (adapting only if the user already granted permission in the active session):

```text
मैं आपके UI/UX को केवल code देखकर नहीं बनाना चाहता। मैं इसे वास्तविक browser में खोलकर भी test करना चाहता हूँ।

इससे हम जाँच सकेंगे:

- Desktop और mobile पर layout सही है या नहीं।
- Chrome में buttons और links काम कर रहे हैं या नहीं।
- Text, images और cards कट तो नहीं रहे।
- Horizontal scrolling तो नहीं आ रही।
- Responsive breakpoints सही काम कर रहे हैं या नहीं।
- Forms, navigation और interactions ठीक हैं या नहीं।
- Browser console में errors तो नहीं हैं।

Windows पर Google Chrome इस्तेमाल करने की सलाह है, क्योंकि इससे वास्तविक browser rendering और responsive testing की जा सकती है।

क्या मुझे Chrome/browser और उपलब्ध device-testing tools इस्तेमाल करने की अनुमति है?
```

Never claim permission was granted before the user approves. Receiving browser permission **never** grants access to private files, personal browser sessions, or unrelated accounts.

---

## 2. Browser Selection & Real Device Permission Boundaries

### Browser Selection
- **Windows:** Recommend **Google Chrome**. Check whether an existing Chrome installation is available and use it without altering the user's browser settings or installing browsers silently without approval.
- **Other Environments:** Use the environment's available browser (preferring Chromium-based automation where supported, and Firefox/WebKit for cross-browser verification when required).

### Physical Device & ADB Permission Gate
Ask explicit user permission **before**:
- Connecting a physical Android device or inspecting it with `adb`
- Installing test builds or running automated tests on a personal/real device
- Capturing screenshots or screen recordings on device, or modifying device settings

Never access personal files, messages, accounts, or private app data. Use emulators/simulators cleanly whenever a real device is unavailable or unapproved.

---

## 3. Responsive Viewport Testing Matrix (With Real-Device Caveat)

Test applicable views across representative presets (**testing viewports is a baseline check, not a guarantee for every physical screen**; Chrome DevTools emulation does not fully replicate physical GPU, keyboard height, touch, or low-RAM behavior — verify on real devices where possible):

- **Mobile:** `320x568`, `360x800`, `375x812`, `390x844`, `412x915`, `430x932`
- **Tablet:** `768x1024`, `820x1180`, `1024x768`
- **Desktop:** `1280x720`, `1366x768`, `1440x900`, `1920x1080`
- **Stress Conditions:** Portrait & landscape orientation, browser zoom, long/multi-line content, small & large font scaling, soft-keyboard visibility, safe areas, dynamic API payloads, and nested scrolling.

---

## 4. Continuous Browser Testing Loop (Test While Building)

Do **not** wait until all UI code is finished:
1. Start the local dev server cleanly and open the target page in the authorized browser (reusing one session where practical without redundant restarts/screenshots).
2. Inspect baseline layout, console, and network behavior first.
3. Implement one meaningful UI section at a time -> reload/hot-reload -> verify section layout, interactions, responsive presets, and console errors -> fix verified issues immediately -> proceed to the next section.

---

## 5. Visual, DevTools & Automated Quality Checks

- **Visual & Interaction Checks:** Text overflow, element overlap, broken images, alignment, spacing, horizontal/vertical overflow, broken navigation/buttons/dropdowns/modals, form validation, loading/empty/error states, focus rings, keyboard navigation, `44px+` touch targets, sticky elements, and footer placement.
- **Browser DevTools Inspection:** Console errors, failed HTTP/API responses, JS runtime errors, CSS/font/image loading failures, accessibility tree issues, rendering/performance bottlenecks, and Cumulative Layout Shift (CLS). Strip authentication tokens, cookies, passwords, and PII from any screenshots or logs.
- **Automated Verification Integration (Reuse Existing Setup First):** Leverage `Playwright` / `Puppeteer` for deterministic multi-viewport navigation/form assertions and console capture, `Lighthouse` for performance/CLS budgets, multi-viewport layout preview tools (e.g., side-by-side responsive browsers), `Chrome DevTools` protocol diagnostics, and `axe-core` for real-browser accessibility baselines paired with manual keyboard audits. Never mark responsive UI complete solely because code compiled.

---

## 6. Execution Workflow & Final Responsive Test Report

`Ask Permission` → `Select Browser` → `Inspect Existing UI` → `Create Markdown Plan` → `Start Dev Server` → `Test Baseline in Browser` → `Implement Incrementally & Retest Viewports` → `Verify Interactions & DevTools` → `Fix Root Causes` → `Report Verified Results`.

Always conclude UI/responsive work with honest evidence (**never claim physical-device testing if only browser emulation ran**):
- Browser used (and version where observed)
- Viewports & orientations tested
- Device or emulator used (`physical device` vs `Chrome emulation` vs `NOT TESTED`)
- Pages/routes inspected
- Console errors & failed network requests
- Responsive defects found and fixed
- Automated & manual checks passed vs. not executed
