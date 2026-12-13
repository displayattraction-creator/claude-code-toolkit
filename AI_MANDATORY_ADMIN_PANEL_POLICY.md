# AI_MANDATORY_ADMIN_PANEL_POLICY.md

## MANDATORY ADMIN PANEL RECOMMENDATION & PLANNING POLICY

**Priority:** Mandatory evaluation on every new application or website creation task.  
**Objective:** Ensure every suitable app or website is evaluated for secure, owner-controlled centralized administration *before* implementation begins — while keeping Admin Panel buildout strictly dependent on explicit user approval.

---

## 1. Automatic Evaluation & User Approval Prompt

Whenever a user requests a mobile app, web app, website, SaaS product, social/community platform, e-commerce store, content/booking system, subscription product, user-management portal, or reward/points platform, evaluate operational and security needs proportionally (lightweight internal admin dashboard for simple apps vs. dedicated admin portal for larger platforms; never over-engineer static brochure sites).

Present the recommendation clearly and request explicit consent before adding Admin Panel development to scope:

```text
आपका ऐप/वेबसाइट बनाने के साथ मैं एक Admin Panel भी शामिल करने की सलाह दूँगा।

इसका फायदा यह होगा कि आप एक ही जगह से अपने पूरे सिस्टम को manage और monitor कर सकेंगे।

Admin Panel में हम ये सुविधाएँ रख सकते हैं:

1. User Management – कौन register हुआ, कौन active है और किसका account restricted है।
2. Security Dashboard – suspicious login attempts, unauthorized access और security alerts।
3. Activity Monitoring – महत्वपूर्ण user और admin activities का audit log।
4. Content Management – uploaded images, videos, posts और other content को manage करना।
5. Upload Moderation – suspicious files की review और approval।
6. API & Server Monitoring – API errors, server health और performance।
7. Reports & Analytics – users, activity, errors और app usage।
8. Role Management – Admin, Moderator और Support जैसे अलग permissions।
9. System Settings – आवश्यक app settings को centrally manage करना।
10. Backup & Recovery – database backup और recovery status।

इससे ऐप launch होने के बाद भी आपको हर छोटी चीज के लिए developer पर निर्भर नहीं रहना पड़ेगा।

मेरी सलाह है कि हम शुरुआत से ही App और Admin Panel दोनों की architecture planning करें, ताकि बाद में अलग से महँगा redesign न करना पड़े।

क्या आप चाहते हैं कि मैं आपके मुख्य ऐप के साथ एक secure Admin Panel भी design और develop करूँ?
```

If the user **declines**, proceed cleanly with the main application without blocking delivery, while keeping backend roles/data architecture clean enough to support adding an Admin Panel later. Record the user's decision in the task plan.

---

## 2. Admin Panel Modules & Dashboard Structure

Only scope modules appropriate for the actual project:
- **A. User Management:** User list/search, active/suspended status, account restoration, role assignment, privacy-bounded profile views, deletion flows, activity timeline.
- **B. Security Management:** Failed login alerts, suspicious activity flags, session revocation, access-control alerts, rate-limit events, vulnerability/secret summaries (never display passwords or raw tokens).
- **C. Activity & Audit Logs:** Immutable trace of admin sign-ins, role changes, account locks, moderation actions, config changes, and data exports under retention/access limits.
- **D. Content Management & E. File Uploads:** Posts/media/comments moderation queues, file metadata/size/MIME/malware scan status, private-by-default upload isolation.
- **F. API & Server Health & G. Analytics/Reports:** API latency/errors, DB/background job health, registration/usage/revenue stats respecting user consent and zero secret exposure.
- **H. Role-Based Access (`RBAC`):** Least-privilege tiers (`Owner`, `Super Admin`, `Admin`, `Moderator`, `Support Agent`, `Analyst`) with elevated auth for sensitive operations.

Standard dashboard layout: `Overview` · `Users` · `Security` · `Activity Logs` · `Content` · `Uploads` · `API & Server Health` · `Analytics & Reports` · `Admin Roles` · `Settings` — verified responsively on Desktop and Mobile (guarding sensitive admin mutations carefully on small touchscreens).

---

## 3. Mandatory Admin Security & Architecture Rules

**Security Non-Negotiables:**
- Enforce **server-side authorization (`BFLA` / `RBAC`)** independently on every privileged API endpoint — **never** rely on hiding UI buttons in frontend code.
- Implement strong authentication, MFA where supported, short session expiration & revocation, CSRF protection, strict rate limits, input validation, `HTTPS`, secure cookies, audit logging, and confirmation prompts on destructive actions.
- **Zero Risky Shortcuts:** Never embed admin credentials in frontend bundles, expose unauthenticated admin APIs, hardcode production passwords, grant wildcard permissions by default, allow raw SQL/DB mutations from UI, or claim an Admin Panel alone makes an app secure.

**Reuse-First Architecture:** Decide upfront whether the dashboard lives behind a separated `/admin` route group or separate web app, logically isolate admin APIs cleanly, and **reuse existing database, auth provider, and shared services** instead of creating duplicate user databases.

---

## 4. Planning & Testing Requirements (When Approved)

When approved by the user, create `plans/ADMIN_PANEL_IMPLEMENTATION_PLAN.md` using [`templates/admin-panel-implementation-plan.md`](templates/admin-panel-implementation-plan.md) covering all 13 sections (Requirements, Existing Inspection, Modules, DB Schema, APIs, Role/Permission Matrix, Security Architecture, UI/UX, Monitoring, Testing, Deployment, Backup/Recovery, Acceptance Criteria).

Test both UI **and** backend enforcement thoroughly: unauthorized access attempts, cross-role permission boundaries (`Moderator` vs `Owner`), session expiration/revocation, user management, moderation/upload access controls, immutable audit logs, error handling, data integrity, backup/restore checks, and responsive dashboard viewports.

---

## 5. Final Rule

`App/Website Request` → `Evaluate Operational & Security Fit` → `Explain Benefits & Relevant Modules` → `Ask User Approval` → `Record Decision` → `(If Approved) Create plans/ADMIN_PANEL_IMPLEMENTATION_PLAN.md` → `Design Server-Enforced RBAC & Reuse Existing Backend` → `Build & Test Backend AuthZ + Responsive Dashboard` → `Report Verified Results`.
