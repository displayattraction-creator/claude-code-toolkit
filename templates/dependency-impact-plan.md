# Dependency & Impact Analysis Plan Template (`plans/DEPENDENCY_IMPACT_<TASK_ID>.md`)

Create this impact blueprint before editing shared pages, services, APIs, Admin/User flows, or DB schemas under [`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](../AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md).

## 1. Original Problem & Scope
- **Task ID:** `TASK-YYYYMMDD-NNN`
- **Problem Statement:** `<defect or requested change>`

## 2. Project Architecture & Connection Audit
- **Connected Frontend Pages & Shared Components:** `<pages, widgets, routes, caches>`
- **Admin Panel Connections:** `<user/content/settings/reports/roles affected>`
- **User Panel Connections:** `<profile, dashboard, activity, notifications, rewards/subscriptions>`
- **Backend APIs, Jobs & Services:** `<endpoints, middleware, webhooks, background workers>`
- **Database Schema & Constraints:** `<tables, foreign keys, indexes, transactions, migrations>`
- **External Integrations:** `<Firebase, auth, payment, storage, push>`

## 3. Forward & Reverse Data Flow Diagram
```text
<Source Input (Admin or User)> -> <API + AuthZ> -> <Authoritative DB/Service> -> <Cache Invalidated> -> <Connected Admin/User/Report Views>
```

## 4. Duplicate Data Investigation & Authoritative Source
- **Suspected Copies Found:** `<none / list locations>`
- **Intentional Audit Snapshots vs. Bugs:** `<distinguish clearly>`
- **Single Source of Truth Designated:** `<authoritative service / table / config>`

## 5. Dependency Classification & Files to Modify
| File / Component | Dependency Type (`Direct`/`Indirect`/`Data`/`API`/`UI`/`Permission`/`Unverified`) | Planned Change | Risk |
| :--- | :--- | :--- | :--- |
| `<path>` | `<Direct / Data / API>` | `<minimal patch>` | `<Low/Med/High>` |

## 6. End-to-End Connected Test Matrix & Results
- **Admin Panel Checks:** `<PASS / FAIL / NOT TESTED>`
- **User Panel & Related Screens:** `<PASS / FAIL / NOT TESTED>`
- **API AuthZ, DB Integrity & Cache Refresh:** `<PASS / FAIL / NOT TESTED>`
- **Error Handling & Unrelated Regression:** `<PASS / FAIL / NOT TESTED>`
