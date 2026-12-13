#!/usr/bin/env python3
"""Validate mandatory pre-flight, task plan, and continuous learning files (stdlib only)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_DOCS = (
    "AI_PREFLIGHT_MASTER_PLAN.md",
    "AI_MANDATORY_PLANNING_AND_LEARNING.md",
    "AI_MANDATORY_RESEARCH_POLICY.md",
    "AI_REAL_WORLD_RESEARCH_AND_COLLABORATION.md",
    "AI_MANDATORY_ADMIN_PANEL_POLICY.md",
    "AI_PROJECT_GROWTH_AGENT_POLICY.md",
    "AI_PINTEREST_UI_UX_RESEARCH_POLICY.md",
    "AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md",
    "AI_FULL_PROJECT_DEPENDENCY_AND_IMPACT_ANALYSIS_POLICY.md",
    "AI_NO_EMOJI_IN_UI_POLICY.md",
    "AI_MANDATORY_UI_LAYOUT_AND_OVERFLOW_AUDIT.md",
    "AI_FAMILIAR_UI_UX_AND_ZERO_LEARNING_CURVE_POLICY.md",
    "AI_MANDATORY_PROJECT_DECOMPOSITION_AND_COMPLETE_EXECUTION.md",
    "Documentation/PC_PERFORMANCE_RECOVERY_LOG.md",
    "Documentation/PROJECT_DATA_FLOW_AND_DEPENDENCIES.md",
    "Documentation/PROJECT_MASTER_PROGRESS.md",
    "Documentation/FINAL_PROJECT_COMPLETION_REPORT.md",
    "PROJECT_DEPENDENCY_GRAPH.md",
    "templates/dependency-impact-plan.md",
    "templates/ui-layout-audit-plan.md",
    "templates/familiar-ux-research-plan.md",
    "templates/project-decomposition-tracker.md",
    "templates/admin-panel-implementation-plan.md",
    "templates/project-growth-agent-pack.md",
    "templates/ui-ux-research-plan.md",
    "references/development-workflow/cli-terminal-browser-access-policy.md",
    "references/ui-quality/browser-and-device-testing-policy.md",
    "learning/ERROR_HISTORY.md",
    "learning/LESSONS_LEARNED.md",
    "learning/PROJECT_KNOWLEDGE.md",
    "research/RESEARCH_INDEX.md",
    "research/TECHNICAL_DECISIONS.md",
    "research/VERIFIED_SOURCES.md",
    "research/MULTI_AI_RESEARCH_LOG.md",
    "research/REAL_WORLD_SOLUTIONS.md",
    "research/VERIFIED_IMPLEMENTATIONS.md",
)

ALLOWED_STATUSES = {
    "DRAFT",
    "AUDITING",
    "READY",
    "IN_PROGRESS",
    "TESTING",
    "BLOCKED",
    "COMPLETED",
    "CANCELLED",
}

TASK_NAME_RE = re.compile(r"^TASK-\d{8}-\d{3}\.md$")
STATUS_RE = re.compile(r"(?im)^\s*-\s*\*\*Status:\*\*\s*`?([A-Z_]+)`?")
SECRET_PATTERNS = (
    re.compile(r"\bnvapi-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bsk-(?:or|ant|proj)?-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z\-_]{20,}\b"),
)


def validate_repo(repo_root: Path) -> list[str]:
    errors: list[str] = []
    if not repo_root.is_dir():
        return [f"Repository root does not exist: {repo_root}"]

    for rel in REQUIRED_DOCS:
        fp = repo_root / rel
        if not fp.is_file() or fp.is_symlink():
            errors.append(f"Missing required planning/learning file: {rel}")
            continue
        text = fp.read_text(encoding="utf-8", errors="replace")
        if not text.strip():
            errors.append(f"Empty planning/learning file: {rel}")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"Potential secret pattern found inside {rel}")

    plans_dir = repo_root / "plans"
    if not plans_dir.is_dir() or plans_dir.is_symlink():
        errors.append("Missing required directory: plans/")
        return errors

    plan_files = sorted(p for p in plans_dir.iterdir() if p.is_file() and p.suffix.lower() == ".md")
    if not plan_files:
        errors.append("plans/ directory must contain at least one TASK-YYYYMMDD-NNN.md plan file")
        return errors

    for plan in plan_files:
        if plan.is_symlink():
            errors.append(f"Plan file cannot be a symlink: plans/{plan.name}")
            continue
        special_headings = None
        if plan.name == "ADMIN_PANEL_IMPLEMENTATION_PLAN.md":
            special_headings = ("## 1. User Requirements", "## 7. Security Architecture", "## 10. Testing Plan")
        elif plan.name.startswith("UI_UX_RESEARCH_") and TASK_NAME_RE.match(plan.name.removeprefix("UI_UX_RESEARCH_")):
            special_headings = (
                "## 1. User Requirement",
                "## 2. Pinterest & Design Platform Research",
                "## 4. Implementation & Browser Verification Plan",
            )
        elif plan.name.startswith("DEPENDENCY_IMPACT_") and TASK_NAME_RE.match(plan.name.removeprefix("DEPENDENCY_IMPACT_")):
            special_headings = (
                "## 1. Original Problem",
                "## 3. Forward & Reverse Data Flow Diagram",
                "## 6. End-to-End Connected Test Matrix",
            )
        elif plan.name.startswith("UI_LAYOUT_AUDIT_") and TASK_NAME_RE.match(plan.name.removeprefix("UI_LAYOUT_AUDIT_")):
            special_headings = (
                "## 1. Pages & Components Inspected",
                "## 2. Screen Sizes & Environments Tested",
                "## 4. Defects Discovered, Fixes Applied & Regression Results",
            )
        elif plan.name.startswith("FAMILIAR_UX_RESEARCH_") and TASK_NAME_RE.match(plan.name.removeprefix("FAMILIAR_UX_RESEARCH_")):
            special_headings = (
                "## 1. Application Context & Target User Expectations",
                "## 3. Familiar Navigation, Icons & Component Strategy",
                "## 4. Realistic First-Time User Scenarios & Usability Validation",
            )
        if special_headings is not None:
            content = plan.read_text(encoding="utf-8", errors="replace")
            for required_heading in special_headings:
                if required_heading not in content:
                    errors.append(f"plans/{plan.name} missing required section '{required_heading}'")
            for pat in SECRET_PATTERNS:
                if pat.search(content):
                    errors.append(f"Potential secret pattern found inside plans/{plan.name}")
            continue
        if not TASK_NAME_RE.match(plan.name):
            errors.append(f"Invalid plan filename format (expected TASK-YYYYMMDD-NNN.md): plans/{plan.name}")
        content = plan.read_text(encoding="utf-8", errors="replace")
        for required_heading in ("## A. Task Information", "## F. Implementation Plan", "## G. Testing Plan"):
            if required_heading not in content:
                errors.append(f"plans/{plan.name} missing required section '{required_heading}'")
        m = STATUS_RE.search(content)
        if not m:
            errors.append(f"plans/{plan.name} missing '- **Status:** <STATUS>' metadata")
        elif m.group(1).upper() not in ALLOWED_STATUSES:
            errors.append(f"plans/{plan.name} has invalid status '{m.group(1)}'")
        for pat in SECRET_PATTERNS:
            if pat.search(content):
                errors.append(f"Potential secret pattern found inside plans/{plan.name}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate mandatory planning & continuous learning artifacts.")
    parser.add_argument("--root", default=str(DEFAULT_ROOT), help="Path to repository root (default: toolkit root)")
    args = parser.parse_args()
    repo_root = Path(args.root).resolve()
    errors = validate_repo(repo_root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    plan_count = len([p for p in (repo_root / "plans").glob("TASK-*.md") if p.is_file()])
    print(f"Valid pre-flight, research, planning & learning system ({plan_count} task plan(s), 3 learning + 6 research records).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
