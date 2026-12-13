# AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md

## AI FULL PROJECT DEPENDENCY, CONNECTION & IMPACT ANALYSIS POLICY

**Priority:** Mandatory before modifying, fixing, replacing, or extending any shared page, component, service, API, database table, or cross-panel flow.  
**Core Rule:** Never fix one page while silently breaking another connected page; never invent a second source of truth without a documented architectural reason; never claim complete impact analysis when connected dependencies remain unverified.

---

## 1. Primary Objective & Six-Layer Connection Audit

Never treat any screen, component, endpoint, table, or service as an isolated unit. Before substantial changes, trace all connected layers:
- **A. Frontend:** Related pages/screens, reusable widgets, parent-child props/events, route tables, local/global state, form submissions, and persisted caches.
- **B. Admin Panel:** Admin dashboard, user/content management, settings, analytics/reports, roles/permissions, admin-modified records displayed to end users, and admin APIs.
- **C. User Panel:** User profile, dashboard, settings, user content, activity/transactions, notifications, rewards/scores/rankings, subscriptions, and every view rendering shared data.
- **D. Backend:** Endpoints, controllers, business logic, services/repositories, auth/authz middleware, background jobs/cron, webhooks, event listeners, and external integrations.
- **E. Database:** Tables/collections, foreign keys, views, triggers, transactions, constraints, indexes, migrations, and record ownership rules.
- **F. External Systems:** Firebase, REST/GraphQL APIs, payment gateways, OAuth providers, cloud storage, FCM/push, analytics, and third-party SDKs.

---

## 2. End-to-End Forward & Reverse Data-Flow Mapping

Verify real source implementations (never guess connections just because UI labels match):
- **Forward Flow:** `Admin Panel -> Admin API -> Backend Service -> Database -> User API -> User Dashboard / Profile / Reports`
- **Reverse Flow:** `User Action / Profile Update -> User API -> Server Validation -> Database -> Cache Invalidation -> Admin Panel / Reports / Dependent Screens`

Keep reusable architecture flows documented in [`Documentation/PROJECT_DATA_FLOW_AND_DEPENDENCIES.md`](Documentation/PROJECT_DATA_FLOW_AND_DEPENDENCIES.md) and structural edges in [`PROJECT_DEPENDENCY_GRAPH.md`](PROJECT_DEPENDENCY_GRAPH.md).

---

## 3. Duplicate Data Detection & Single Source of Truth

Investigate whether the same logical entity (user profile fields, subscription status, reward balances, app settings, API caches) is maintained separately in multiple tables, constants, or caches:
1. Confirm whether copies represent the same logical entity or intentional performance/historical audit snapshots.
2. Identify the **authoritative source of truth** per domain, every reader, every writer, synchronization path, failure behavior, and stale-cache risk.
3. Prefer reading from and writing to one authoritative service/record per domain, invalidating or refreshing dependent caches atomically on commit, and preserving intentional audit history. **Never merge or delete seemingly duplicate records blindly without explicit approval.**

---

## 4. Impact Analysis, No-Partial-Fix & Migration Safety

Before modifying shared code on substantial tasks, create `plans/DEPENDENCY_IMPACT_[TASK_ID].md` using [`templates/dependency-impact-plan.md`](templates/dependency-impact-plan.md), classifying directly/indirectly affected files, Admin/User UIs, APIs, DB schemas, caches, permissions, and tests (`Direct`, `Indirect`, `Data`, `API`, `UI`, `Permission`, `Optional`, or `Unverified`).

### Database & Data Migration Safety
Inspect schema constraints, affected queries, orphan/duplicate records, and backward compatibility; prepare transactional reversible migrations and verified backups; **never delete production data or run destructive migrations without explicit approval**.

### No Partial Fix Policy
A fix is complete only when: original defect is fixed, Admin & User panels stay synchronized, related APIs/DB records/permissions/caches remain consistent, zero duplicate data sources are introduced, and end-to-end connected workflows + error paths are tested (or explicitly marked `NOT TESTED` / `BLOCKED` if unrun).

---

## 5. Final Execution Flow

`Inspect Dependencies` → `Trace Forward & Reverse Data Flows` → `Verify Single Source of Truth` → `Create plans/DEPENDENCY_IMPACT_<TASK_ID>.md` → `Safely Update Authoritative Code & Caches` → `Test Entire Connected Chain (Admin + User + API + DB + Permissions + Regressions)` → `Update PROJECT_DEPENDENCY_GRAPH.md`.
