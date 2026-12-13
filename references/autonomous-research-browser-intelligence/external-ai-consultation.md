# External AI Consultation & Token Optimization

> **Governing Policy:** Governed by [`AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md`](../../AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md) — treat external AIs as collaborators rather than unverified authorities, keep secrets/private repos confidential, never bypass login/CAPTCHA gates, verify package/API claims against official docs/code, and log actual consultations in [`research/MULTI_AI_RESEARCH_LOG.md`](../../research/MULTI_AI_RESEARCH_LOG.md).

## Automatic ChatGPT Planning Workflow

For **substantial new software projects**:
1. Inspect the existing project and identify its category.
2. Check if an authorized browser is available.
3. If available, open `https://chatgpt.com/` and submit a structured planning request (project description, target platform, requirements, tech stack, UI/UX & responsive constraints, security/performance needs) using [AI Consultation Request](../../templates/ai-consultation-request.md).
4. Evaluate the response, cross-check critical technical decisions, and feed validated findings into **Universal Product Architect (UPA)** and **Human-Centered UI Engineer (HCUI)**.
5. If the browser is unavailable, proceed with local planning capabilities and **do not claim ChatGPT was consulted**.
6. Do not repeatedly submit the same planning request when project context has not changed.

## AI Specialization Routing

| Platform | Best Routed For |
| :--- | :--- |
| **ChatGPT** | Product architecture, UI/UX planning, system design |
| **Gemini** | Google ecosystem, Firebase, Android, location/geo research |
| **DeepSeek** | Algorithms, coding approaches, technical debugging |
| **Claude** | Code review, long technical analysis, architecture critique |
| **Perplexity** | Source verification, current references, citations |
| **Grok** | Alternative technical perspectives |

Use **one** external AI when sufficient; consult multiple only for high-impact or uncertain decisions.

## Token & Cost Optimization

1. Inspect existing repository docs and skills first.
2. Search official documentation directly before consulting external AIs.
3. Ask focused questions; never send entire repositories, secrets, or personal data.
4. Summarize findings rather than copying long transcripts.
5. Cache verified research with source URLs and dates.
6. Remember that browser-based AI chats still consume user account quota.

## Autonomous Problem-Solving Loop

1. Identify the problem and inspect relevant source code.
2. Check existing project files, skills, and official documentation.
3. If uncertainty remains, query [data/ai-platforms-catalog.json](../../data/ai-platforms-catalog.json) offline using `python scripts/ai_platforms_catalog.py --category <cat> --browser-consultable-only` to select **one** best-matched official AI platform.
4. Route a focused, sanitized question to the selected external AI via an authorized browser (for example `chatgpt.com` for responsive UI/UX and architecture planning, `perplexity.ai` or `notebooklm.google.com` for source-cited research, `claude.ai` or `chat.deepseek.com` for debugging/code review, or `v0.app`/`relume.io` for UI structure).
5. Cross-check critical claims against local code, docs, and tests; never trust external suggestions blindly.

## Multi-Category IDE Escalation Matrix (118 Platforms / 12 Functional Groups)

When an IDE coding agent lacks architectural clarity, domain research, visual design direction, or troubleshooting certainty:
1. **Pick the Narrowest Category First:**
   - **Architecture & Multi-Device Planning:** `ai_chatbots_and_assistants` (`ChatGPT`, `Claude`, `Gemini`, `DeepSeek`, `Duck.ai`)
   - **Citation-Backed & Paper Research:** `ai_research_and_planning` (`NotebookLM`, `Perplexity`, `Consensus`, `Elicit`, `SciSpace`, `Exa`, `Tavily`, `Napkin AI`)
   - **App Scaffolding & Coding Sandboxes:** `ai_coding_and_app_development` (`v0`, `Bolt.new`, `Lovable`, `Firebase Studio`, `Claude Code`, `Google AI Studio`, `OpenRouter`)
   - **UI/UX Layout & Wireframing:** `ai_website_and_ui_ux_design` (`Figma AI`, `Relume`, `Framer`, `Uizard`, `Visily`)
   - **Media, Docs & Automation Workflows:** Query `ai_image_generation`, `ai_video_generation`, `ai_voice_and_tts`, `ai_music_generation`, `ai_automation_and_agents`, `ai_models_and_api_platforms`, `ai_documents_and_presentations`, or `ai_business_and_marketing` via `scripts/ai_platforms_catalog.py`.
2. **Strict Data Hygiene Before Prompting:** Never paste `.env` secrets, API keys, database credentials, PII, or confidential proprietary source files into third-party AI websites — send only minimized, anonymized problem summaries.
3. **Never Bypass Auth or CAPTCHA Gates:** If any website requires login, 2FA, paid subscription, or anti-bot verification, pause and ask the user to sign in or handle the challenge directly in the visible browser.
