# AI MANDATORY UI LAYOUT, OVERFLOW & VISUAL QUALITY AUDIT POLICY

**Purpose:** Mandatory live rendered layout, overflow, responsive viewport, and visual quality verification policy for all UI implementations.  
**Related Policies:** [`references/ui-quality/browser-and-device-testing-policy.md`](references/ui-quality/browser-and-device-testing-policy.md) · [`AI_NO_EMOJI_IN_UI_POLICY.md`](AI_NO_EMOJI_IN_UI_POLICY.md) · [`AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md`](AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md) · [`templates/ui-layout-audit-plan.md`](templates/ui-layout-audit-plan.md)

---

## 1. PRIMARY OBJECTIVE

The AI agent MUST inspect every UI implementation for layout defects, text overflow, button overflow, card overflow, clipping, alignment issues, responsiveness problems, and visual inconsistencies.

A UI task is **NOT** complete simply because the code compiles or the application launches.

The actual rendered interface must be inspected and tested.

The goal is to deliver a polished, professional, responsive, production-quality interface without broken layouts.

---

## 2. BUTTON QUALITY AUDIT

Inspect every button, including:

- Primary buttons
- Secondary buttons
- Icon buttons
- Navigation buttons
- Submit buttons
- Login and signup buttons
- Admin action buttons
- Floating action buttons
- Dialog buttons
- Bottom navigation items

Verify:

1. Button text fits within its available width.
2. Button text does not unexpectedly wrap into two or more lines.
3. Text is not clipped or hidden.
4. Button does not overflow its parent container.
5. Icon and text alignment is correct.
6. Button height and width are appropriate (touch targets 44px+ where applicable).
7. Buttons do not overlap each other.
8. Buttons have sufficient spacing.
9. Long translated labels are handled correctly.
10. Touch targets are sufficiently large.
11. Hover, focus, pressed, disabled, and loading states display correctly.
12. Loading indicators do not push text outside the button.
13. Buttons remain usable at small screen sizes.

Do not force every button label onto one line if that makes the layout unusable. Use a suitable responsive layout or a deliberate full-width button where necessary.

---

## 3. CARD QUALITY AUDIT

Inspect every card and container.

Verify:

- Text stays inside the card.
- Images stay within their intended boundaries.
- No content spills outside the card.
- No unexpected horizontal scrolling.
- No overlapping elements.
- No clipped titles or descriptions.
- Correct padding and margins.
- Consistent card heights where appropriate.
- Correct internal alignment.
- Long usernames and URLs are handled (`min-width: 0`, wrapping, or safe wrapping helpers).
- Dynamic content does not break the layout.
- Responsive grid and column behavior works.
- Cards expand appropriately when content requires it.

Never hide important content merely to make an overflow warning disappear.

---

## 4. TEXT AND TYPOGRAPHY AUDIT

Inspect all text elements:

- Headings and subheadings
- Paragraphs and labels
- Button text and navigation labels
- Table cells
- Form validation messages
- Notifications and dialog content
- User-generated content and dynamic values

Check:

1. Text wrapping
2. Unexpected two-line button labels
3. Text clipping
4. Ellipsis usage
5. Line height
6. Font size
7. Font weight
8. Letter spacing
9. Contrast and readability
10. Long words and unbroken strings
11. Multilingual text (such as Hindi and English)
12. Different font rendering across devices
13. Dynamic content and localization
14. Screen-reader accessibility

Use truncation only when appropriate and preserve access to the complete information.

---

## 5. RESPONSIVE SCREEN SIZE TESTING

Test layouts at the following representative viewport sizes:

### Mobile
- `320 x 568`
- `360 x 800`
- `375 x 812`
- `390 x 844`
- `412 x 915`
- `430 x 932`

### Tablet
- `600 x 960`
- `768 x 1024`
- `820 x 1180`
- `1024 x 1366`

### Desktop
- `1280 x 720`
- `1366 x 768`
- `1440 x 900`
- `1920 x 1080`

Also test actual device sizes when available.

Do not assume that a design working at `390px` will work at `320px` or on tablets.

---

## 6. COMPLETE PAGE LAYOUT AUDIT

Inspect:

- Header, navbar, sidebar, main content, footer
- Breadcrumbs, tabs, modals, dropdowns, popovers, drawers
- Tables, forms, charts, search bars, pagination
- Floating elements and sticky elements

Check for:

- Horizontal scrolling and unwanted vertical scrolling
- Overlapping sections and broken grid layouts
- Uneven spacing and incorrect alignment
- Fixed-width elements and incorrect positioning
- Z-index problems and content hidden behind navigation
- Sticky header collisions and safe-area issues on mobile
- Keyboard covering input fields
- Broken modal scrolling

---

## 7. IMAGE AND MEDIA AUDIT

Inspect all visual media (images, SVGs, icons, videos, thumbnails, avatars, banners, backgrounds, product images).

Verify:

1. Correct aspect ratio
2. No unintended stretching
3. Correct `object-fit` and cropping
4. No broken image placeholders
5. No overflow outside containers
6. Appropriate resolution
7. Lazy loading where suitable
8. Responsive scaling
9. Correct border radius and clipping
10. Accessible alternative text where appropriate

---

## 8. TABLE AND DATA VISUALIZATION AUDIT

Verify:

- Tables fit their containers (`overflow-x: auto` or stacked mobile cards when appropriate).
- Columns remain readable and long values do not break the layout.
- Mobile table behavior is usable.
- Horizontal scrolling is intentional when necessary.
- Charts resize correctly; legends and labels remain visible; tooltips are not clipped; dynamic datasets do not overlap.

---

## 9. INTERACTION AND STATE AUDIT

Test all relevant UI states:

- Default, Hover, Focus, Active, Pressed
- Disabled, Loading, Success, Error, Empty
- Expanded, Collapsed, Selected, Validation failure

Check that changing a state does not cause unexpected layout shifts, clipping, or overlap.

---

## 10. REAL BROWSER, VISUAL SCREENSHOT & DEVICE INSPECTION

When authorized, use Chrome DevTools, Playwright, browser automation, responsive device emulation, Flutter integration tests, Android Emulator or physical Android devices, and platform UI inspectors.

After every meaningful UI change:

- Capture before/after screenshots across representative Mobile, Tablet, and Desktop viewports when visual tools are available.
- Compare screenshots side-by-side not only for overflow, but also for **spacing balance, alignment, typography consistency, contrast, and overall visual polish**.
- Record browser console errors, layout/rendering problems, keyboard focus behavior, navigation flow, and touch interactions.

Never claim a physical device test when only browser emulation was performed.

---

## 11. AUTOMATED OVERFLOW DETECTION

Where the technology stack supports it, implement automated overflow checks:

- Document horizontal overflow (`document.documentElement.scrollWidth > document.documentElement.clientWidth`)
- Element bounding boxes and unexpected clipping on buttons, cards, and text containers
- Viewport-specific assertions and screenshot regression tests

Example Playwright overflow check:

```javascript
const overflow = await page.evaluate(() => {
  return {
    documentWidth: document.documentElement.scrollWidth,
    viewportWidth: document.documentElement.clientWidth,
    horizontalOverflow:
      document.documentElement.scrollWidth >
      document.documentElement.clientWidth
  };
});

if (overflow.horizontalOverflow) {
  throw new Error("Unexpected horizontal overflow detected");
}
```

Example text/container clipping diagnostic check (adapt selectors cleanly and exempt intentional scroll containers):

```javascript
const clippedElements = await page.locator(
  "button, .card, .text-content"
).evaluateAll(elements =>
  elements.filter(element =>
    element.scrollWidth > element.clientWidth ||
    element.scrollHeight > element.clientHeight
  ).map(element => ({
    tag: element.tagName,
    className: element.className,
    width: element.clientWidth,
    scrollWidth: element.scrollWidth,
    height: element.clientHeight,
    scrollHeight: element.scrollHeight
  }))
);
```

---

## 12. AUTOMATIC BUG FIXING

When a UI defect is discovered:

1. Identify its root cause.
2. Inspect the relevant component and parent layout.
3. Check shared styles and reusable components.
4. Check responsive breakpoints.
5. Check whether dynamic or localized data causes the problem.
6. Implement the smallest reliable fix.
7. Re-test the affected screen and connected screens using the same component.
8. Verify that no unrelated UI has broken.

Do not use random fixed widths, arbitrary heights, excessive negative margins, or `overflow: hidden` masking hacks as quick fixes. Prefer responsive layouts, `min-width: 0` / flexible constraints, proper wrapping, and reusable design-system rules.

---

## 13. REGRESSION TESTING

After fixing any layout issue, re-check:

- Other screens using the same component
- Admin Panel and User Panel
- Mobile, Tablet, and Desktop layouts
- Light and dark themes
- Long, short, and localized (Hindi/English) content
- Loading, empty, and error states

---

## 14. UI QUALITY REPORT

Create [`plans/UI_LAYOUT_AUDIT_<TASK_ID>.md`](templates/ui-layout-audit-plan.md) documenting:

- Pages and components inspected
- Screen sizes tested (`Mobile`, `Tablet`, `Desktop`) and environment type (physical vs. emulation)
- Button overflow, card overflow, text clipping, image/media, responsive, and state findings
- Before/after visual screenshot comparison notes
- Defects discovered, root causes, fixes implemented, regression results, and any remaining issues or `NOT TESTED` checks

---

## 15. SEVERITY CLASSIFICATION

- **Critical:** Important content or controls inaccessible.
- **High:** Buttons, forms, or navigation broken.
- **Medium:** Text clipping, overlapping cards, or responsive defects.
- **Low:** Minor spacing, alignment, or cosmetic inconsistencies.

Fix Critical and High issues before considering the task complete.

---

## 16. FINAL MANDATORY RULE

NEVER MARK A UI TASK COMPLETE JUST BECAUSE THE CODE COMPILES.

ALWAYS INSPECT THE ACTUAL RENDERED UI AND COMPARE VISUAL STATES.

NEVER ALLOW UNINTENDED BUTTON OVERFLOW, CARD OVERFLOW, TEXT CLIPPING, ELEMENT OVERLAPPING, OR BROKEN RESPONSIVE LAYOUTS.

THE FINAL RESULT MUST BE VISUALLY CLEAN, FUNCTIONAL, RESPONSIVE, AND CONSISTENT ACROSS SUPPORTED DEVICES.

A UI IS COMPLETE ONLY AFTER VISUAL INSPECTION, BEFORE/AFTER SCREENSHOT REVIEW WHERE SUPPORTED, AUTOMATED CHECKS WHERE AVAILABLE, AND REGRESSION TESTING.
