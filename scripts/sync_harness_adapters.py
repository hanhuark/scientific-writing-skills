#!/usr/bin/env python3
"""Keep shared workspace discovery entries linked to the canonical skills."""

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def planned_adapters(root):
    root = root.resolve()
    result = {}
    for source in sorted((root / "skills").glob("*/SKILL.md")):
        text = source.read_text(encoding="utf-8")
        frontmatter = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
        if not frontmatter:
            raise ValueError(f"Missing skill frontmatter: {source}")
        fields = dict(re.findall(r"^(name|description):[ \t]*(.+)$", frontmatter[1], re.M))
        name = fields.get("name", "").strip()
        description = fields.get("description", "").strip()
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name != source.parent.name:
            raise ValueError(f"Skill name must match its folder: {source}")
        if not description or not source.resolve().is_relative_to(root):
            raise ValueError(f"Invalid skill source: {source}")
        target = root / ".agents" / "skills" / name / "SKILL.md"
        if not target.resolve().is_relative_to(root):
            raise ValueError(f"Adapter target leaves the repository: {target}")
        result[target] = (
            f"---\nname: {name}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n\n"
            f"# {name}\n\n"
            "Read and follow the "
            f"[canonical skill](../../../skills/{name}/SKILL.md). "
            "Resolve its relative links from that canonical folder.\n\n"
            "This entry supports workspace discovery in Antigravity, Cursor, "
            "and other hosts that read `.agents/skills/`. Keep the complete "
            "repository available. For a standalone installation, copy the "
            "canonical skill packages with their references and helpers.\n"
        )
    if not result:
        raise ValueError("No canonical skills found")
    return result


def sync(root, check=False):
    expected = planned_adapters(root)
    actual = set((root / ".agents/skills").glob("*/SKILL.md"))
    problems = [f"obsolete adapter: {path.relative_to(root)}" for path in sorted(actual - expected.keys())]
    for path, content in expected.items():
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        if check:
            problems.append(f"missing or stale adapter: {path.relative_to(root)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    args = parser.parse_args()
    problems = sync(ROOT, args.check)
    for problem in problems:
        print(problem)
    if not problems:
        print("Workspace skill adapters are current.")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
