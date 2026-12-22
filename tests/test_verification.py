"""Synthetic cases only. No author exemplars or source downloads."""
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location("helper", ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


compare = load("skills/scientific-writing/scripts/compare_revisions.py")
evidence = load("skills/claim-source-verification/scripts/check_evidence.py")
benchmark = load("scripts/score_private_edits.py")
profile = load("scripts/sync_author_profile.py")


class VerificationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.old = self.folder / "before.txt"
        self.new = self.folder / "after.txt"

    def test_scope_and_citations(self):
        self.old.write_text(r"Only A reached 80% \cite{a}. B reached 85%.", encoding="utf-8")
        self.new.write_text(r"A reached 85% \cite{b}. B reached 80%.", encoding="utf-8")
        item, = compare.review(self.old, self.new)
        self.assertIn("Only", item["removed_tokens"])
        self.assertIn(r"\cite{b}", item["added_tokens"])
        self.assertNotIn("80%", item["added_tokens"])
        self.assertIn("85%", item["after"])
        self.assertEqual(list(compare.review(self.old, self.old)), [])

    def test_docx_table(self):
        path = self.folder / "a.docx"
        with ZipFile(path, "w") as archive:
            archive.writestr("word/document.xml",
                             '<doc xmlns="urn:example"><tbl><p><r><t>42</t></r></p></tbl></doc>')
        self.assertEqual(compare.blocks(path), ["42"])

    def test_source_changes(self):
        sample = ROOT / "skills/claim-source-verification/assets/evidence.csv"
        self.assertIn("unavailable", evidence.check(sample, self.folder)["c1"])
        source = self.folder / "source.txt"
        source.write_bytes(b"synthetic")
        sha = hashlib.sha256(source.read_bytes()).hexdigest()
        header = sample.read_text(encoding="utf-8").splitlines()[0]
        row = f"id,Results,Claim,method,reported,S1,p2,case B,direct,2026-01-01,,source.txt,{sha},v1,Checked"
        self.old.write_text(header + "\n" + row, encoding="utf-8")
        self.assertFalse(evidence.check(self.old, self.folder))
        self.new.write_text(header + "\n" + row.replace("Claim", "New claim"), encoding="utf-8")
        self.assertEqual(evidence.check(self.new, self.folder, self.old)["id"], ["changed"])
        source.write_bytes(b"updated")
        self.assertIn("source hash mismatch", evidence.check(self.old, self.folder)["id"])
        self.new.write_text(header + "\n" + row.replace("source.txt", "../source.txt"), encoding="utf-8")
        self.assertIn("out-of-scope", evidence.check(self.new, self.folder)["id"][0])

    def test_partial_support(self):
        sample = ROOT / "skills/claim-source-verification/assets/evidence.csv"
        self.new.write_text(sample.read_text(encoding="utf-8").replace("unavailable", "partial"),
                            encoding="utf-8")
        issues = evidence.check(self.new, self.folder)["c1"]
        self.assertIn("partial", issues)
        self.assertIn("missing locator", issues)

    def test_private_scores(self):
        a, b = "The probe is cold", "The probe is warm"
        self.assertEqual(benchmark.score(a, b, b), (100, 25, 25, 100))
        self.assertEqual(benchmark.score(a, b, a), (75, 0, 0, 0))
        self.old.write_text('{"A":"original"}', encoding="utf-8")
        self.new.write_text('{"B":"revised"}', encoding="utf-8")
        with self.assertRaises(ValueError):
            list(benchmark.evaluate([self.old, self.new, self.old]))

    def test_ned3_routes(self):
        commands = ROOT / "commands"
        for action, mode in (("revise", "revising"), ("draft", "revising"), ("polish", "polishing")):
            text = (commands / f"ned3-{action}.md").read_text(encoding="utf-8")
            self.assertIn(f"**{mode} mode**", text)
        for old, target in (("draft", "draft"), ("revise", "polish")):
            text = (commands / f"han-hu-{old}.md").read_text(encoding="utf-8")
            self.assertIn(f"(ned3-{target}.md)", text)
        self.assertEqual(profile.SOURCE.name, "ned3-research-style.md")
        self.assertTrue(profile.generated().startswith("# NED3 Research-Writing Style"))
        for reference in (profile.SOURCE, profile.TARGET):
            alias = reference.with_name("han-hu-research-style.md")
            self.assertIn("(ned3-research-style.md)", alias.read_text(encoding="utf-8"))

    def test_profile(self):
        self.assertEqual(profile.generated(), profile.TARGET.read_text(encoding="utf-8"))
        self.assertIn("first person to a minimum", profile.generated())
