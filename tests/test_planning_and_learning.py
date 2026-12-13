from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_planning_and_learning  # noqa: E402


class TestPlanningAndLearning(unittest.TestCase):
    def test_bundled_planning_and_learning_valid(self) -> None:
        errors = validate_planning_and_learning.validate_repo(REPO_ROOT)
        self.assertEqual(errors, [])

    def test_rejects_bad_plan_name_invalid_status_or_secret(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "learning").mkdir()
            (root / "plans").mkdir()
            for doc in validate_planning_and_learning.REQUIRED_DOCS:
                target_doc = root / doc
                target_doc.parent.mkdir(parents=True, exist_ok=True)
                target_doc.write_text("# Doc\nVerified content.\n", encoding="utf-8")
            bad_plan = root / "plans" / "bad_plan.md"
            bad_plan.write_text(
                "## A. Task Information\n- **Status:** UNKNOWN\n"
                "## F. Implementation Plan\n## G. Testing Plan\n"
                + ("ghp_" + "A" * 20),
                encoding="utf-8",
            )
            errors = validate_planning_and_learning.validate_repo(root)
            self.assertTrue(any("Invalid plan filename format" in e for e in errors))
            self.assertTrue(any("invalid status" in e for e in errors))
            self.assertTrue(any("Potential secret pattern" in e for e in errors))

    def test_accepts_valid_admin_panel_plan_and_checks_headings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "learning").mkdir()
            (root / "plans").mkdir()
            for doc in validate_planning_and_learning.REQUIRED_DOCS:
                target_doc = root / doc
                target_doc.parent.mkdir(parents=True, exist_ok=True)
                target_doc.write_text("# Doc\nVerified content.\n", encoding="utf-8")
            admin_plan = root / "plans" / "ADMIN_PANEL_IMPLEMENTATION_PLAN.md"
            admin_plan.write_text(
                "## 1. User Requirements\n## 7. Security Architecture\n## 10. Testing Plan\n",
                encoding="utf-8",
            )
            self.assertEqual(validate_planning_and_learning.validate_repo(root), [])
            admin_plan.write_text("## 1. User Requirements\n", encoding="utf-8")
            errors = validate_planning_and_learning.validate_repo(root)
            self.assertTrue(any("Security Architecture" in e for e in errors))

            admin_plan.unlink()
            ui_plan = root / "plans" / "UI_UX_RESEARCH_TASK-20261214-001.md"
            ui_plan.write_text(
                "## 1. User Requirement & Existing Screen Audit\n"
                "## 2. Pinterest & Design Platform Research\n"
                "## 4. Implementation & Browser Verification Plan\n",
                encoding="utf-8",
            )
            self.assertEqual(validate_planning_and_learning.validate_repo(root), [])
            ui_plan.write_text("## 1. User Requirement & Existing Screen Audit\n", encoding="utf-8")
            ui_errors = validate_planning_and_learning.validate_repo(root)
            self.assertTrue(any("Pinterest & Design Platform Research" in e for e in ui_errors))

            ui_plan.unlink()
            dep_plan = root / "plans" / "DEPENDENCY_IMPACT_TASK-20261214-001.md"
            dep_plan.write_text(
                "## 1. Original Problem & Scope\n"
                "## 3. Forward & Reverse Data Flow Diagram\n"
                "## 6. End-to-End Connected Test Matrix & Results\n",
                encoding="utf-8",
            )
            self.assertEqual(validate_planning_and_learning.validate_repo(root), [])
            dep_plan.write_text("## 1. Original Problem & Scope\n", encoding="utf-8")
            dep_errors = validate_planning_and_learning.validate_repo(root)
            self.assertTrue(any("Forward & Reverse Data Flow" in e for e in dep_errors))

            dep_plan.unlink()
            layout_plan = root / "plans" / "UI_LAYOUT_AUDIT_TASK-20261214-001.md"
            layout_plan.write_text(
                "## 1. Pages & Components Inspected\n"
                "## 2. Screen Sizes & Environments Tested\n"
                "## 4. Defects Discovered, Fixes Applied & Regression Results\n",
                encoding="utf-8",
            )
            self.assertEqual(validate_planning_and_learning.validate_repo(root), [])
            layout_plan.write_text("## 1. Pages & Components Inspected\n", encoding="utf-8")
            layout_errors = validate_planning_and_learning.validate_repo(root)
            self.assertTrue(any("Screen Sizes & Environments Tested" in e for e in layout_errors))

            layout_plan.unlink()
            ux_plan = root / "plans" / "FAMILIAR_UX_RESEARCH_TASK-20261214-001.md"
            ux_plan.write_text(
                "## 1. Application Context & Target User Expectations\n"
                "## 3. Familiar Navigation, Icons & Component Strategy\n"
                "## 4. Realistic First-Time User Scenarios & Usability Validation\n",
                encoding="utf-8",
            )
            self.assertEqual(validate_planning_and_learning.validate_repo(root), [])
            ux_plan.write_text("## 1. Application Context & Target User Expectations\n", encoding="utf-8")
            ux_errors = validate_planning_and_learning.validate_repo(root)
            self.assertTrue(any("Realistic First-Time User Scenarios" in e for e in ux_errors))


if __name__ == "__main__":
    unittest.main()
