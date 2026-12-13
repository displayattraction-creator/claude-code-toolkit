# Reuse-First Architecture & Central Navigation / Browser Policy

> **Non-Negotiable Rule:** Never create a new page, screen, route, service, controller, provider, or reusable UI component before searching the existing codebase for an equivalent implementation to reuse or minimally extend.

## 1. Mandatory Pre-Implementation Inspection
Before creating or modifying features:
1. Map the full directory tree, feature modules, and shared utility folders.
2. Inventory existing pages/screens, bottom-navigation destinations, and drawer items.
3. Inspect the central router/navigation configuration (for example declarative `GoRouter` tables in Flutter, nested `React Router` configs on web, or typed `React Navigation` stacks/tabs in React Native).
4. Search existing UI primitives (app bars, bottom navigation shells, buttons, loaders, error/empty states, dialogs, search bars, browser controls, media viewers, forms, auth UI).
5. Search existing centralized services, state providers/controllers, WebView/browser controllers, push notification handlers, analytics, logging, and database repositories.
6. Verify functionality by symbol and implementation lookup — never assume a feature is absent from filenames alone.

## 2. Reuse-Before-Creating Priority Order
Resolve every feature request strictly in this order:
1. Reuse an existing page or screen.
2. Reuse an existing shared UI component or design-system primitive.
3. Extend an existing service.
4. Extend an existing controller or state provider (using narrowed selectors like `ref.watch(provider.select(...))` to prevent unnecessary rebuilds).
5. Extract repeated logic across callers into one shared helper/module.
6. Create a new page or file **only** when the domain requirement is genuinely new and distinct.

## 3. Centralized Browser / WebView Architecture & Lifecycle Security
Applications must maintain **one** centralized Browser Page / screen:
- **Single Destination & Typed Params:** Every internal web link routes to the central Browser Page receiving the target URL (plus optional title/mode metadata) via route parameters — never build duplicate browser screens per feature.
- **Navigation, Progress & Controls:** Centralize back (`canGoBack`/`goBack`), forward (`canGoForward`/`goForward`), reload, linear loading progress, offline/HTTP error states, history, and scroll/page state retention in that single implementation.
- **Strict URL & Bridge Security:** Allowlist `https://` URLs (and explicit local dev origins if required) inside navigation interception (`NavigationDelegate` / URL interceptors) before loading; reject `javascript:`, `file://`, and unvalidated `intent://` schemes, route external schemes via configured external-link policies, and never expose privileged JS bridges (`JavascriptChannel` / `addJavascriptInterface`) to untrusted web pages.
- **Single-Controller Lifecycle Ownership:** Instantiate and dispose the WebView controller strictly inside owning screen/tab lifecycle boundaries (`initState` / `dispose`). **Never attach a single active `WebViewController` to more than one mounted `WebViewWidget` simultaneously.** Multi-controller isolation per tab is permitted only when explicit multi-tab browsing is required.

## 4. Centralized Route Registry & State Preservation Rules
- Define **one** canonical route table/registry with unique route paths and names (`StatefulShellRoute.indexedStack` for persistent tabs in Flutter, nested layout `<Outlet />` routes in React Router, or typed navigators + `useFocusEffect` cleanup in React Navigation).
- Prohibit ad-hoc duplicate navigation implementations or duplicate bottom-navigation destinations; invoke existing named-route helpers consistently.
- Preserve tab/route state across switches without re-initializing root services or listeners.

## 5. Standardized Components & Centralized Services
- **Shared Components:** App bars, bottom navigation, primary/secondary buttons, loading indicators, error states, modal dialogs, search bars, browser controls, image/video viewers, form fields, and authentication screens.
- **Centralized Services:** HTTP/API client, authentication/session refresh, connectivity watcher, image caching (`cacheWidth`/`memCacheWidth`), video playback manager, browser manager, notifications, analytics, structured logging, and database/repository access. Keep clean layer separation (UI Widgets -> Controllers/Providers -> Repositories/Services) and avoid per-screen re-initialization.

## 6. Pre-Creation Duplicate Detection & Minimal Change Management
Before writing any new file:
- Search filenames, class/symbol names, widget structures, and helper functions semantically to detect functional duplicates before creation.
- Identify all affected callers, plan minimal scoped changes preserving existing features, avoid unrelated formatting churn, and run project static/lint/duplication checks (`Semgrep`, strict JS lint, `flutter analyze`, coverage/architecture checks).

## 7. Mandatory Post-Change Verification & Reuse Audit Report
After implementing changes, verify:
- Zero duplicate routes, pages, services, or controllers added.
- Forward, back, deep-link, state-preservation, and edge URL handling work cleanly.
- Relevant unit, widget/UI, and static analysis checks pass without weakening assertions.

Include a concise **Reuse Audit Summary** in every task closeout:
- Existing components reused
- Existing pages reused
- New files created (with justification)
- Existing files modified
- Duplicate implementations prevented
- Tests & analyzers executed
- Remaining gaps or limitations
