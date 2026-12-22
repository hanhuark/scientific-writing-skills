"""Report changed prose blocks and sensitive tokens for manual review."""
import argparse
import json
import re
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

TOKEN = re.compile(
    r"\\(?:[a-z]*cite[a-z]*|[a-z]*ref|label)\*?(?:\[[^\]]*\])*\{[^}]+\}"
    r"|\[[0-9, –-]+\]|\b(?:fig(?:ure)?|table|eq)\.?\s*~?\(?\d+[a-z]?"
    r"|[+−-]?\d+(?:[.,]\d+)*(?:[eE][+-]?\d+)?(?:\s*(?:percentage points?|%|°[CF]|W/cm²|mm|kg|Pa))?"
    r"|\b(?:no|not|never|without|only|excluded|independent|assumed|measured|"
    r"simulated|predicted|caused|associated|significant|validated)\b", re.I
)


def blocks(path):
    if path.suffix.lower() == ".docx":
        with ZipFile(path) as archive:
            root = ET.fromstring(archive.read("word/document.xml"))
        paragraphs = ["".join(t.text or "" for t in p.findall(".//{*}t"))
                      for p in root.findall(".//{*}p")]
    else:
        paragraphs = re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig"))
    return [" ".join(x.split()) for x in paragraphs if x.strip()]


def review(before, after):
    a, b = blocks(before), blocks(after)
    if not a or not b:
        raise ValueError("no readable paragraphs on one or both sides")
    for action, i, j, k, n in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if action == "equal":
            continue
        old, new = "\n".join(a[i:j]), "\n".join(b[k:n])
        left, right = (Counter(TOKEN.findall(t)) for t in (old, new))
        yield {"change": action, "before_blocks": list(range(i + 1, j + 1)),
               "after_blocks": list(range(k + 1, n + 1)),
               "removed_tokens": left - right, "added_tokens": right - left,
               "before": old, "after": new}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    try:
        report = list(review(**vars(parser.parse_args())))
    except (BadZipFile, ET.ParseError, KeyError, OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    raise SystemExit(int(bool(report)))
