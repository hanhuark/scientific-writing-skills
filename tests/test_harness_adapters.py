"""Check discovery adapters without making paid model or host calls."""

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "sync_harness_adapters.py"


class HarnessAdaptersTest(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location("adapters", SCRIPT)
        self.adapters = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.adapters)
        self.sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(self.sandbox.cleanup)
        self.root = Path(self.sandbox.name)
        self.skill = self.root / "skills" / "scientific-writing" / "SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text(
            "---\nname: scientific-writing\n"
            "description: Revise scientific prose with the author.\n---\n"
            "\n# Scientific Writing\n\nCanonical instructions stay here.\n",
            encoding="utf-8",
        )

    def test_adapter_links_to_complete_canonical_package(self):
        self.assertEqual(self.adapters.sync(self.root), [])
        adapter = self.root / ".agents/skills/scientific-writing/SKILL.md"
        content = adapter.read_text(encoding="utf-8")
        self.assertIn("../../../skills/scientific-writing/SKILL.md", content)
        self.assertTrue((adapter.parent / "../../../skills/scientific-writing/SKILL.md").is_file())
        self.assertNotIn("Canonical instructions stay here", content)
        self.assertEqual(self.adapters.sync(self.root, check=True), [])

    def test_check_reports_drift_without_changing_files(self):
        self.adapters.sync(self.root)
        adapter = self.root / ".agents/skills/scientific-writing/SKILL.md"
        adapter.write_text("stale adapter\n", encoding="utf-8")
        self.assertTrue(self.adapters.sync(self.root, check=True))
        self.assertEqual(adapter.read_text(encoding="utf-8"), "stale adapter\n")

    def test_renamed_skill_reports_obsolete_adapter(self):
        self.adapters.sync(self.root)
        self.skill.write_text(self.skill.read_text().replace("scientific-writing", "renamed-writing"))
        self.skill.parent.rename(self.root / "skills/renamed-writing")
        problems = self.adapters.sync(self.root, check=True)
        self.assertTrue(any("obsolete" in problem for problem in problems))

    def test_rejects_a_name_that_escapes_the_discovery_root(self):
        self.skill.write_text(self.skill.read_text().replace("name: scientific-writing", "name: ../../outside"))
        with self.assertRaises(ValueError):
            self.adapters.sync(self.root)
        self.assertFalse((self.root / "outside").exists())

    def test_rejects_a_name_that_differs_from_its_folder(self):
        self.skill.write_text(self.skill.read_text().replace("name: scientific-writing", "name: other-writing"))
        with self.assertRaises(ValueError):
            self.adapters.sync(self.root)

    def test_repository_adapters_are_current(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--check"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
