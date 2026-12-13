# AI_PROJECT_GROWTH_AGENT_POLICY.md

## COMPLETE PROJECT GROWTH, CONTENT & BROWSER AUTOMATION AGENT

**Priority:** Mandatory project consideration on every new app, website, SaaS, game, or digital product task.  
**Mission:** Evaluate and (once approved by the user) establish a dedicated Project Growth Agent sharing verified project memory to handle content, marketing, SEO, store launch assets, documentation, and owner-authorized browser workflows safely.

---

## 1. Automatic Evaluation & User Approval

When a user builds a new app, website, SaaS product, game, or digital platform:
1. Evaluate whether a dedicated **Project Growth Agent** (`agents/PROJECT_GROWTH_AGENT.md`) adds real value.
2. Explain its benefits and recommend relevant capabilities proportionally.
3. Ask the user explicitly whether to include it — **never force acceptance** and never block an app if declined.
4. Once approved, scaffold using [`templates/project-growth-agent-pack.md`](templates/project-growth-agent-pack.md) grounded strictly in verified product capabilities (`PROJECT_INDEX.md`, `ARCHITECTURE.md`, `COMPONENT_REGISTRY.md`, `PRODUCT_OVERVIEW.md`, `BRAND_GUIDELINES.md`, `CHANGELOG.md`).

---

## 2. Growth Agent Responsibilities (Factual Product Alignment Only)

- **A. Content Creation:** Captions, social posts, blog articles, product copy, landing copy, app descriptions, FAQs, tutorials, user guides, release notes, announcements, email/promo drafts, video scripts, hashtags, and taglines — reflecting **only implemented/verified product features** (never invent statistics, testimonials, partnerships, or features).
- **B. Marketing Management:** Audience/competitor research, content calendars, campaign drafts, launch & distribution plans (*pair with [`references/ads-and-marketing-mcp/`](references/ads-and-marketing-mcp/README.md); never publish or spend ad budget without explicit approval*).
- **C. Social Media Adaptation:** Adapt messaging per platform (`Instagram`, `Facebook`, `LinkedIn`, `X`, `YouTube`) rather than spamming identical copy everywhere.
- **D. SEO & Website Content:** Titles, meta descriptions, keywords, structured data recommendations, sitemap/internal-linking suggestions, and conservative status notes (*pair with [`references/seo-visibility/`](references/seo-visibility/README.md); never guarantee search rankings or indexing*).
- **E. Store Launch Assets:** Play Store/App Store descriptions, release notes, promo copy, screenshot captions, privacy-policy checklists, and launch announcements (*pair with [`references/seo-visibility/aso-discovery.md`](references/seo-visibility/aso-discovery.md) and [`docs/launch-announcement.md`](docs/launch-announcement.md)*).
- **F. Documentation:** Product overview, feature guides, FAQs, troubleshooting, admin guides, API docs, onboarding guides, and release history kept synchronized with actual code.

---

## 3. Shared Browser Sessions, Explicit Publish Gates & Account Security

### Browser & Account Access Boundaries
1. Identify the target platform and explain why browser access is needed.
2. Ask the user to open or authorize the platform in an existing authenticated browser session.
3. Let the user perform login and MFA themselves — **never** ask for passwords, cookies, or access tokens in chat, never store credentials in Markdown files/logs, and never bypass CAPTCHAs or platform rate limits/protections.
4. Do not claim browser session access when unavailable.

### Hard Separation: Preparation vs. Public Action
Agents may prepare drafts, calendars, blog Markdown, email copy, and metadata autonomously, **but MUST obtain explicit user approval (showing final exact content + target destination) before**:
- Publishing a post, blog, video, or store listing update
- Sending emails/campaigns or replying publicly
- Modifying account settings or access/ownership permissions
- Launching paid ad campaigns, spending budgets, or deleting published content

Never treat general Chrome/browser access as blank authorization to publish or spend.

---

## 4. Content Workflow, Persistent Library & Analytics Discipline

**Deliverable Workflow:** Identify deliverable & audience -> check verified product/brand facts -> run proportional market research only when needed -> draft cleanly -> audit factual accuracy, spelling, readability, brand voice, and platform rules -> present preview for approval -> publish only after explicit consent -> track in `content/`.

Maintain structured tracking files (`content/CONTENT_CALENDAR.md`, `SOCIAL_MEDIA_CONTENT.md`, `BLOG_IDEAS.md`, `PUBLISHED_CONTENT.md`, `CONTENT_PERFORMANCE.md`) using real observed engagement/traffic metrics only (**never invent analytics numbers**). Avoid duplicate or repetitive posts.

---

## 5. Multi-Agent Project Orchestration Architecture

Coordinate specialized roles using **one shared verified project & brand memory** (so agents never re-read full chat histories or contradict product facts):
- **Master AI Orchestrator:** Coordinates scope, shared memory, approvals, and quality gates.
- **Development Agent:** Builds & maintains core app/website (`AI_PREFLIGHT_MASTER_PLAN.md`, Reuse-First & Flutter/UI quality).
- **Security Agent:** Static/dynamic auditing, secret hygiene, RBAC/AuthZ (`SKILL.md`, Domains `01`–`18`).
- **Research Agent:** Local/official/multi-AI evidence gathering (`AI_MANDATORY_RESEARCH_POLICY.md`, `AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md`).
- **Admin Agent:** Secure owner dashboard & moderation (`AI_MANDATORY_ADMIN_PANEL_POLICY.md`).
- **Growth & Analytics Agents:** Content, SEO, launch readiness, documentation, and real observed performance reviews (`AI_PROJECT_GROWTH_AGENT_POLICY.md`).

---

## 6. Final Execution Flow

`Project Created` → `Evaluate Growth Agent Fit` → `Explain Benefits & Request Approval` → `(If Approved) Create agents/PROJECT_GROWTH_AGENT.md` → `Inspect Verified Project & Brand Docs` → `Prepare Content/SEO/Launch Drafts` → `Request Account Authorization` → `Preview & Obtain Explicit Publish Approval` → `Execute Authorized Action` → `Record Outcomes & Iterate`.
