"""Offline unit tests for scripts/mcp_and_skill_audit.py."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import mcp_and_skill_audit  # noqa: E402


class TestMcpAndSkillAudit(unittest.TestCase):
    def test_mcp_selector_classification_across_ecosystems(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            cfg = root / ".mcp.json"
            cfg.write_text(
                json.dumps(
                    {
                        "mcpServers": {
                            "pinned-npm": {"command": "npx", "args": ["-y", "@scope/server@1.2.3"]},
                            "mutable-npm": {"command": "npx", "args": ["-y", "example-mcp@latest"]},
                            "range-npm": {"command": "npx", "args": ["--package=foo@^2.0.0", "foo"]},
                            "pinned-uvx": {"command": "uvx", "args": ["--from", "mytool==0.4.1", "mytool"]},
                            "bare-uvx": {"command": "uvx", "args": ["unpinned-tool"]},
                            "pinned-docker": {
                                "command": "docker",
                                "args": ["run", "--rm", "-i", "ghcr.io/org/srv@sha256:" + ("a" * 64)],
                            },
                            "tag-docker": {"command": "docker", "args": ["run", "--rm", "org/srv:1.0.0"]},
                        }
                    }
                ),
                encoding="utf-8",
            )
            results = {r["server"]: r for r in mcp_and_skill_audit.audit_mcp_config(cfg)}
            self.assertEqual(results["pinned-npm"]["result"], "SAFE")
            self.assertEqual(results["mutable-npm"]["result"], "HIGH")
            self.assertEqual(results["range-npm"]["result"], "MEDIUM")
            self.assertEqual(results["pinned-uvx"]["result"], "SAFE")
            self.assertEqual(results["bare-uvx"]["result"], "HIGH")
            self.assertEqual(results["pinned-docker"]["result"], "SAFE")
            self.assertEqual(results["tag-docker"]["result"], "HIGH")

    def test_hidden_unicode_and_portable_workspace_path_checks(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "poisoned.md").write_text("safe text\u200bhidden instruction\n", encoding="utf-8")
            findings = mcp_and_skill_audit.scan_hidden_unicode_and_directives(root)
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0]["check"], "hidden_unicode")

            ok_path = mcp_and_skill_audit.validate_portable_workspace_path(root, "sub/file.txt")
            self.assertTrue(str(ok_path).endswith("file.txt"))
            for bad in ("../escape.txt", "CON.txt", "nul", "report.txt:ads", "trailing."):
                with self.assertRaises(ValueError):
                    mcp_and_skill_audit.validate_portable_workspace_path(root, bad)


if __name__ == "__main__":
    unittest.main()
