# AI MANDATORY PROJECT DECOMPOSITION & COMPLETE EXECUTION POLICY

**Purpose:** Ensure large or multi-page applications are systematically broken down into Modules -> Features -> Pages and completed page-by-page with verified data, real integrations, cross-page sync, and passing tests.  
**Related Policies:** [`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md) · [`AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`](AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md) · [`AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md`](AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md) · [`Documentation/PROJECT_MASTER_PROGRESS.md`](Documentation/PROJECT_MASTER_PROGRESS.md) · [`Documentation/FINAL_PROJECT_COMPLETION_REPORT.md`](Documentation/FINAL_PROJECT_COMPLETION_REPORT.md)

---

## 1. PRIMARY OBJECTIVE

No matter how large, complex, or time-consuming a project is, the AI agent MUST divide it into manageable modules, features, tasks, and individual pages.

The AI must complete every required part systematically instead of implementing the entire project superficially. A project is **NOT** complete merely because its main screen looks finished. Every required page, feature, data field, interaction, and connection must be implemented and verified.

---

## 2. MANDATORY PROJECT DECOMPOSITION

Before implementation, divide the complete project into a clear hierarchy:

```text
Project
├── Modules
│   ├── Features
│   │   ├── Pages
│   │   │   ├── Components
│   │   │   ├── Data Requirements
│   │   │   ├── API Connections
│   │   │   └── Tests
│   │   └── Feature Tests
│   └── Module Tests
└── Final Integration Tests
```

For every module, identify:

- Purpose, required pages, and reusable components
- User workflows and Admin workflows
- Data, backend, database, and external integration requirements
- Dependencies, security requirements, and testing requirements

Do not start a large implementation without understanding its overall structure.

---

## 3. PAGE-BY-PAGE IMPLEMENTATION

Work through every required page individually. For each page:

1. Understand the page's purpose.
2. Inspect existing implementation.
3. Identify reusable components.
4. Research appropriate UX and UI patterns ([`AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md`](AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md)).
5. Define all required sections.
6. Identify every required data field.
7. Identify backend and API dependencies.
8. Implement the complete layout.
9. Connect actual data sources.
10. Implement every required interaction.
11. Add loading, empty, success, and error states.
12. Validate responsive behavior and overflow ([`AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md`](AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md)).
13. Test functionality.
14. Check connected pages ([`AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md`](AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md)).
15. Record completion evidence.

Do not leave a page partially implemented while reporting the entire module as complete.

---

## 4. COMPLETE DATA POPULATION POLICY

The AI MUST NOT leave required data fields empty, incomplete, randomly populated, or filled with misleading placeholder content.

Cover complete data requirements across: user profiles, admin records, product catalogs, categories, descriptions, media, prices, dates, status fields, settings, reports, statistics, notifications, tables, forms, API responses, and database relationships.

Rules:

1. Use verified data from the actual project or authorized source.
2. Validate required fields, types, and formats.
3. Verify foreign-key relationships, pagination, totals, null/optional handling, missing records, and duplicates.
4. Clearly label sample or seed data used during local testing vs. production data.
5. Never present fabricated statistics as real results.
6. If real data or an upstream feed is unavailable, identify the missing source and report the limitation explicitly instead of inventing values.

---

## 5. NO FAKE COMPLETION POLICY

The following do **NOT** count as completed functionality:

- Empty pages containing only headings
- Buttons that do nothing or route nowhere
- Forms without working submission, validation, and feedback
- Tables showing arbitrary disconnected sample rows
- Dashboards displaying fabricated statistics
- Unconnected API endpoints or unpersisted user/admin settings
- Broken/missing images or Lorem Ipsum / placeholder copy left in production screens
- Admin actions that do not affect authoritative data, or user actions that do not persist
- Features that only appear functional in a static screenshot

Every implemented feature must have defined, verified end-to-end behavior.

---

## 6. MODULE COMPLETION GATES

Each module must pass five sequential stages before being marked `COMPLETE`:

- **Stage A — Research:** Requirements understood, existing code inspected, dependencies identified, UX/UI patterns reviewed.
- **Stage B — Planning:** Pages listed, data requirements mapped, tasks logged, risks identified, tests planned.
- **Stage C — Implementation:** Required pages built, shared components reused, real data connected, interactions & responsive layouts completed.
- **Stage D — Validation:** Page-level tests, data validation, API/DB connection checks, UI layout/overflow audit, security checks, and regression tests passed.
- **Stage E — Completion:** Evidence recorded, any remaining defects logged, module status updated, dependencies verified.

---

## 7. DEPENDENCY AND CROSS-PAGE VALIDATION

Before completing any page, verify all connections across: other user pages, Admin Panel, shared components, backend services, APIs, database tables, AuthN/AuthZ, notifications, reports/analytics, background jobs, and external integrations.

When two or more pages display the same logical data, confirm they read from and update one authoritative Single Source of Truth rather than leaving connected views inconsistent.

---

## 8. DATA COMPLETENESS AND ACCURACY AUDIT

Maintain an explicit data completeness checklist per module:

| Data Requirement | Status |
| :--- | :--- |
| Required fields identified | Pending |
| Data source verified | Pending |
| API connection verified | Pending |
| Database relationship verified | Pending |
| Missing data handled | Pending |
| Duplicate data checked | Pending |
| Validation completed | Pending |
| UI data display tested | Pending |

Do not mark a module complete while required data is unverified or missing.

---

## 9. PROJECT PROGRESS TRACKING

Track overall decomposition, per-module counts, and page-level status inside [`Documentation/PROJECT_MASTER_PROGRESS.md`](Documentation/PROJECT_MASTER_PROGRESS.md) (or scaffold via [`templates/project-decomposition-tracker.md`](templates/project-decomposition-tracker.md)):

- Total modules, features, and required pages
- Completed, in-progress, pending, blocked, and failed pages
- Test execution status, data completeness, integration status, and known defects

Use strictly these statuses:

`NOT_STARTED` · `PLANNED` · `IN_PROGRESS` · `BLOCKED` · `TESTING` · `FAILED` · `COMPLETE`

Never mark a page `COMPLETE` merely because its UI markup or file was created.

---

## 10. TASK BREAKDOWN AND TOKEN EFFICIENCY

For large projects:

- Work one logical task/module at a time from critical dependencies outward.
- Checkpoint progress in `Documentation/PROJECT_MASTER_PROGRESS.md` and `learning/PROJECT_KNOWLEDGE.md` after each verified milestone.
- Reuse shared documentation, component registries, and verified APIs instead of repeating codebase scans or rewrites.
- Resume cleanly from the last verified checkpoint if execution hits session limits.

---

## 11. FAILURE AND BLOCKER MANAGEMENT

If a page or module is blocked:

1. Identify the exact blocker and verified root cause.
2. Map dependent tasks cleanly.
3. Preserve passing code and record already-completed items honestly.
4. Propose the smallest safe resolution and continue independent modules/pages where safe.
5. Never skip difficult pages silently or mask incomplete screens.

---

## 12. FINAL PROJECT-WIDE AUDIT

Before declaring an entire application finished, confirm:

- Every module and required page exists and functions end-to-end.
- Real data sources are connected, validated, and persisted cleanly across User and Admin Panels.
- Authentication, permissions, APIs, DB relations, responsive layouts (`320px–1920px`), and zero-overflow UI quality pass together.
- Security checks, integration tests, regression tests, and project docs are complete.

---

## 13. FINAL DELIVERY REPORT

Create or update [`Documentation/FINAL_PROJECT_COMPLETION_REPORT.md`](Documentation/FINAL_PROJECT_COMPLETION_REPORT.md) covering:

1. Project scope, total modules, total required pages, completed vs. incomplete pages
2. Implemented features, data completeness results, API & DB verification
3. Admin & User Panel consistency, UI/UX audit summary, security audit summary
4. Executed test results, known limitations, remaining blockers, and final completion status

Clearly separate **Verified**, **Partially Verified**, and **Unverified** capabilities.

---

## 14. FINAL MANDATORY RULE

NO MATTER HOW LARGE THE PROJECT IS:

- Break it into small, manageable modules and account for every single required page.
- Never build 10 showcase screens cleanly while leaving 20 secondary screens empty, disconnected, or broken.
- Never build a polished frontend over missing backend persistence or fabricated dashboard numbers.
- Save checkpoint evidence after each completed stage and deliver only a tested, connected, data-consistent system.
