# Project Growth Agent & Content Pack Template

Use this starter template whenever the user approves creating a **Project Growth Agent** alongside a product under [`AI_PROJECT_GROWTH_AGENT_POLICY.md`](../AI_PROJECT_GROWTH_AGENT_POLICY.md). Instantiate only the folders/files actually needed for the project.

## Recommended Directory Layout
```text
PROJECT/
├── agents/
│   ├── PROJECT_GROWTH_AGENT.md   # Role, verified product scope, publish approval gate
│   ├── CONTENT_AGENT.md          # Optional split when volume is high
│   ├── MARKETING_AGENT.md
│   ├── SEO_AGENT.md
│   └── LAUNCH_AGENT.md
├── branding/
│   ├── BRAND_GUIDELINES.md       # Voice, palette tokens, naming, prohibited claims
│   └── PRODUCT_OVERVIEW.md       # Strictly verified implemented features only
├── content/
│   ├── CONTENT_CALENDAR.md
│   ├── SOCIAL_MEDIA_CONTENT.md
│   ├── BLOG_IDEAS.md
│   ├── PUBLISHED_CONTENT.md
│   └── CONTENT_PERFORMANCE.md
└── documentation/
    ├── USER_GUIDE.md
    ├── FAQ.md
    └── RELEASE_NOTES.md
```

## Starter Schema: `agents/PROJECT_GROWTH_AGENT.md`
```markdown
# PROJECT_GROWTH_AGENT.md

- **Product:** <Verified App / Website Name>
- **Shared Sources of Truth:** `PROJECT_INDEX.md`, `branding/PRODUCT_OVERVIEW.md`, `branding/BRAND_GUIDELINES.md`, `CHANGELOG.md`
- **Allowed Autonomous Actions:** Draft blogs, platform-tailored social posts, SEO metadata drafts, Store copy drafts, FAQs, user guides, release notes inside `content/` and `documentation/`.
- **Hard Approval Gates (Pause & Show Exact Content + Destination):** Publishing posts/articles, sending campaigns/emails, replying publicly, launching ads/spend, updating Store listings, or altering account settings.
- **Safety Rules:** Never claim unimplemented features, never invent customer testimonials/metrics, never store passwords/cookies/tokens in Markdown, never bypass login/CAPTCHA gates.
```

## Starter Tracking Table: `content/CONTENT_CALENDAR.md` & `PUBLISHED_CONTENT.md`
| ID | Deliverable | Target Platform | Status (`DRAFT`/`APPROVED`/`PUBLISHED`) | Source Material | Observed Performance (`NOT TESTED` until measured) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CNT-001` | Launch overview post | LinkedIn / X / Blog (adapted per channel) | `DRAFT` | `CHANGELOG.md`, `branding/PRODUCT_OVERVIEW.md` | `NOT TESTED` |
