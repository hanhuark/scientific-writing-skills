"""Generate the literature specialist's local copy of the author profile."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills"
SOURCE = ROOT / "scientific-writing/references/han-hu-research-style.md"
TARGET = ROOT / "research-writing-literature/references" / SOURCE.name


def generated():
    def local(match):
        link = match[1]
        if not (TARGET.parent / link).exists():
            link = "../../scientific-writing/references/" + link
        return "](" + link + ")"

    text = SOURCE.read_text(encoding="utf-8")
    return re.sub(r"\]\(([\w.-]+\.md)\)", local, text)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    if parser.parse_args().check:
        if TARGET.read_text(encoding="utf-8") != generated():
            raise SystemExit("Run python scripts/sync_author_profile.py")
    else:
        TARGET.write_text(generated(), encoding="utf-8", newline="\n")
