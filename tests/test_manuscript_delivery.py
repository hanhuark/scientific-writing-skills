"""Guard the default delivery instructions and their entry points."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/scientific-writing"
GUIDE = SKILL / "references/manuscript-revision-submission.md"


class DeliveryTests(unittest.TestCase):
    def test_shared_delivery_routes(self):
        routes = [SKILL / "SKILL.md"]
        routes.extend(SKILL / "references" / f"{name}.md" for name in (
            "polishing-mode", "revising-mode", "correction-scope",
            "writing-preferences-and-checks", "manuscript-intake-and-defaults",
        ))
        routes.extend(ROOT / "skills" / name / "SKILL.md" for name in (
            "reviewer-author-loop", "research-writing-literature",
        ))
        routes.extend(ROOT / "commands" / f"{name}.md" for name in (
            "polish", "revise", "improve-manuscript", "reviewer-loop",
            "author-guided-writing", "ned3-polish",
        ))
        for path in routes:
            with self.subTest(path=path):
                routes_to_guide = re.findall(
                    r"\]\(([^)]+)#highlighted-manuscript\)", path.read_text(encoding="utf-8")
                )
                self.assertIn(GUIDE, [(path.parent / link).resolve() for link in routes_to_guide])

    def test_each_format_has_three_distinct_outputs(self):
        text = GUIDE.read_text(encoding="utf-8").split("\n## Highlighted Manuscript\n", 1)[1]
        scope = text.split("\n## ", 1)[0]
        for suffix in ("pdf", "docx"):
            for version in ("clean", "red", "tracked"):
                self.assertIn(f"name-{version}.{suffix}", scope)
        self.assertIn("native Word Track Changes", scope)
        self.assertIn("accepting this round", scope)
        self.assertIn("rejecting them", scope)
        self.assertIn("explicit delivery instructions", scope)
        self.assertIn("pasted prose", scope)
