# AI FAMILIAR UI/UX & ZERO LEARNING CURVE POLICY

**Purpose:** Ensure every UI/UX design prioritizes human usability, predictability, and familiar mental models so users understand how to navigate and complete tasks immediately without a tutorial.  
**Related Policies:** [`references/human-centered-ui-engineer/user-psychology-and-familiarity.md`](references/human-centered-ui-engineer/user-psychology-and-familiarity.md) · [`AI_PINTEREST_UI_UX_RESEARCH_POLICY.md`](AI_PINTEREST_UI_UX_RESEARCH_POLICY.md) · [`AI_NO_EMOJI_IN_UI_POLICY.md`](AI_NO_EMOJI_IN_UI_POLICY.md) · [`AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`](AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md) · [`templates/familiar-ux-research-plan.md`](templates/familiar-ux-research-plan.md)

---

## 1. PRIMARY OBJECTIVE

The AI agent MUST design interfaces using familiar, widely adopted UI/UX patterns that users already understand from commonly used applications, websites, and digital products.

The objective is to make every project intuitive and easy to use from the first interaction. Users should not have to learn a completely new interaction system just to perform an ordinary task. Aesthetics matter, but ease of use without a tutorial always takes priority over visual novelty alone.

---

## 2. FOLLOW ESTABLISHED DESIGN PATTERNS

Before designing any screen, identify the type of application and its standard user interaction patterns.

Study how everyday features actually work in widely understood products such as:

- Google applications and Google Maps
- Apple applications
- WhatsApp, Instagram, YouTube, and Facebook
- Amazon and established e-commerce flows
- Microsoft applications
- Popular banking and productivity applications

Use these products as usability and UX workflow references, **not** as designs to copy. Select interaction patterns appropriate for the application's real domain and audience.

---

## 3. FAMILIAR NAVIGATION SYSTEM

Prefer established, predictable navigation structures:

### Mobile Applications
- Bottom navigation for major top-level destinations
- Top app bar for page titles and common actions
- Drawer navigation for larger secondary navigation structures
- Back navigation in standard platform locations
- Search icon or search field in familiar positions
- Tabs for switching between related sections
- Floating action button only for a single clear primary creation/action flow

### Web & Desktop Applications
- Familiar top navigation
- Left sidebar for dashboard and Admin Panel products
- Breadcrumbs for deep hierarchical navigation
- Predictable top-right or sidebar account/profile and settings menus
- Clear page titles and primary call-to-action placement

Do not invent unusual navigation gestures or hidden menus without a compelling usability justification.

---

## 4. STANDARD INTERACTION PATTERNS

Use predictable user-expected behaviors across:

- Buttons and action menus
- Search, filtering, and sorting
- Forms, field labels, and inline validation
- Dropdown menus, tabs, dialogs, and confirmations
- Notifications, pagination, profile menus, and settings
- Upload controls, refresh actions, loading indicators, empty states, and error messages

An interaction must behave the way users reasonably expect it to behave. Do not make buttons, icons, or gestures trigger surprising side effects.

---

## 5. PREDICTABLE ICONS AND CONTROLS

Use universally recognizable icon meanings consistently:

- Magnifying glass -> Search
- Gear -> Settings
- Bell -> Notifications
- House -> Home
- User silhouette -> Profile / Account
- Pencil -> Edit
- Trash can -> Delete
- Three-dot menu -> Overflow / More actions
- Directional arrow -> Back / Navigation
- Eye -> Show / Hide visibility
- Lock -> Security / Privacy

Use installed professional SVG/icon libraries (per [`AI_NO_EMOJI_IN_UI_POLICY.md`](AI_NO_EMOJI_IN_UI_POLICY.md)). Never use emojis as UI icons. Every icon-only control must include an accessible label (`aria-label` / semantics label) and clear purpose.

---

## 6. CONSISTENT DESIGN SYSTEM

Create or reuse one central design system, maintaining consistency across:

- Colors, semantic roles, light/dark themes
- Typography, font hierarchy, line heights, and spacing
- Buttons, inputs, cards, borders, shadows, and elevation
- Icons, navigation bars, dialogs, and responsive breakpoints

Buttons and shared primitives must behave and look consistent across pages unless an intentional semantic variation (e.g., destructive action) is required.

---

## 7. USER EXPECTATION AND COGNITIVE LOAD

Minimize user effort and cognitive friction:

- Keep primary actions immediately discoverable and visually prominent.
- Use plain, familiar labels instead of clever jargon.
- Avoid unnecessary multi-step detours or buried essential controls.
- Group related settings and features logically.
- Provide clear confirmation, feedback, cancellation, and recovery paths, especially for destructive actions.
- Never make an interface complex merely to appear futuristic or experimental.

---

## 8. RESEARCH REAL-WORLD USER EXPERIENCE

Before building any major user flow:

1. Identify how users already accomplish the same task in popular applications.
2. Research established UX patterns (alongside visual research in [`AI_PINTEREST_UI_UX_RESEARCH_POLICY.md`](AI_PINTEREST_UI_UX_RESEARCH_POLICY.md) — never relying on visual screenshots alone).
3. Inspect official platform guidelines (Material Design, Apple HIG) and Mobbin / live UX references when accessible.
4. Compare at least two practical interaction options when a workflow has trade-offs.
5. Select the clearest, lowest-friction pattern, adapt it to project needs, and document the rationale.

Never invent research findings or claim to have inspected an application that was not actually checked.

---

## 9. PLATFORM-NATIVE BEHAVIOR

Respect each platform's natural conventions:

- **Android:** Material Design navigation, back behavior, dialogs, sheets, and touch targets.
- **iOS:** Apple Human Interface Guidelines navigation, swipe back, action sheets, and typography.
- **Web:** Standard web hyperlinks, keyboard focus/tabbing, responsive grids, and accessible semantics.
- **Desktop:** Keyboard shortcuts, sidebar/window conventions, and pointer hover/context expectations.

---

## 10. DO NOT COPY BLINDLY

Familiarity means using intuitive interaction patterns, **never** cloning another product's brand, proprietary visual layout, logos, or copyrighted assets. Create an original identity tailored to the user's product while keeping interactions effortless.

---

## 11. TEST WITH REALISTIC FIRST-TIME USER SCENARIOS

Evaluate every core flow as if someone is opening the app for the very first time:

- Can a new user locate the main action immediately?
- Is every button label and icon unmistakable without tooltips or manuals?
- Can Settings, Search, Notifications, and Back navigation be found instinctively?
- Do forms show clear inline errors and straightforward cancellation/recovery?
- Are common tasks completed in minimal steps on Mobile, Tablet, and Desktop layouts?

---

## 12. USABILITY VALIDATION

Before marking a major UI flow complete, verify:

- Navigation predictability and consistency across screens
- Clear labels, zero misleading jargon, and accessible controls
- Minimal steps for everyday tasks
- Responsive parity across Mobile, Tablet, and Desktop

Do not claim an interface has zero learning curve unless real usability walkthroughs or first-time scenario checks support it. Report any unverified flows honestly as `NOT TESTED`.

---

## 13. DESIGN DECISION DOCUMENTATION

Document pattern research and usability decisions using [`templates/familiar-ux-research-plan.md`](templates/familiar-ux-research-plan.md) at:

`plans/FAMILIAR_UX_RESEARCH_<TASK_ID>.md`

Include application type, target user expectations, comparable apps studied, references inspected, selected patterns, navigation/component strategy, platform & accessibility notes, design rationale, and usability validation outcomes.

---

## 14. FINAL MANDATORY RULE

Prioritize clarity, familiarity, predictability, and usability over experimental UI gimmicks. A design is truly successful only when beauty and structure empower users to succeed naturally from their very first interaction without needing a tutorial.
