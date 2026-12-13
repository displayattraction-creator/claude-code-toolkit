# Autonomous Development Workflow

A **cross-cutting capability** guiding AI coding agents to understand context, discover actual tool capabilities, research responsibly, plan efficiently, and respect approval boundaries—kept separate from the 18 numbered security domains. Pair with root control gate [AI_PREFLIGHT_MASTER_PLAN.md](../../AI_PREFLIGHT_MASTER_PLAN.md).

## On-Demand Loading
Load only the files relevant to the current task:
- [Problem Framing & Project Context](problem-framing-and-project-context.md) — Understand the requested outcome, existing stack/constraints, and reusable consumer `templates/project-context.md`.
- [Capability & Tool Discovery](capability-and-tool-discovery.md) — Inspect actual agent tools vs. app-provider adapters using honest states (`available and verified`, `available but not verified`, `partially supported`, `requires user setup`, `unavailable`).
- [Research & Repository Evaluation](research-and-repository-evaluation.md) — Evaluate external libraries/tools safely with explicit approval before installation.
- [Category-Aware Planning](category-aware-planning.md) — Research reputable category patterns for functional inspiration while keeping developer requirements primary.
- [Assets & External Tools](assets-and-external-tools.md) — Safe browser/design/media workflows, consent gates, and asset verification.
- [Efficient Workflows & Learning](efficient-workflows-and-learning.md) — Token-efficient repo-map/symbol indexing, terminal output filtering (without hiding errors), failure-loop guards, minimal-diff editing, and 7-file cross-session project memory checkpoints (`templates/project-memory-pack.md`).
- [Reuse-First Architecture & Central Navigation / Browser Policy](reuse-first-and-navigation-architecture.md) — Pre-creation codebase/route/service inspection (`go_router`, `React Router`, `React Navigation`, `Riverpod`), centralized single-controller `webview_flutter` Browser Page rules, duplicate prevention, minimal-change planning, and mandatory Reuse Audit reporting.
- [Mandatory CLI, Terminal & Browser Access Policy](cli-terminal-browser-access-policy.md) — Upfront project-level Terminal/CLI, Chrome, DevTools, and Android ADB/Emulator permission prompt, Windows tooling reuse, CLI self-diagnostics, single dev-server live reproduce-fix-retest loop, and safe terminal approval boundaries.

## Templates
- [Development Plan Template](../../templates/development-plan.md)
- [Project Context Template](../../templates/project-context.md)
- [Project Memory Pack Template](../../templates/project-memory-pack.md)
- [browser-and-external-ai-research.md](browser-and-external-ai-research.md) — Task-aware browser research boundaries and external AI planning adapter contract.
- [creative-assets-and-playbooks.md](creative-assets-and-playbooks.md) — Design/icon/image/video workflows, research-informed content, and `draft` playbook lifecycle.
- Machine-readable capability registry: [`data/agent-capability-registry.json`](../../data/agent-capability-registry.json) (validated by `scripts/agent_capability_registry.py`).
- [free-tools-and-3d-video.md](free-tools-and-3d-video.md) — Free/OSS-first tool hierarchy, safe installation, and 3D animation/video workflows.
- [media-video-tts-and-ai-generation.md](media-video-tts-and-ai-generation.md) — Programmatic video (`Motion Canvas`, `Manim`, `MoviePy`, `Remotion` license note), local/neural TTS (`Kokoro`, `Piper`, `Qwen3-TTS`, `F5-TTS`), diffusion `.safetensors` hygiene, and voice/likeness consent gates.
- Reusable skill template & registry: [`templates/reusable-skill.md`](../../templates/reusable-skill.md), [`data/skill-playbooks.json`](../../data/skill-playbooks.json) (validated by `scripts/skill_playbook_registry.py`).
- [universal-project-setup.md](universal-project-setup.md) — 22-step `"Setup this repository."` workflow, canonical/multi-agent config, and `scripts/setup_repository.py`.
- Setup templates: [`templates/setup-plan.md`](../../templates/setup-plan.md), [`templates/setup-report.md`](../../templates/setup-report.md).
