#!/usr/bin/env python3
"""Scan a document for placeholders, hidden text, and injected instructions.

Polishing-mode mechanical pass. Reports; never edits.

Usage:
    python scan_document_hygiene.py FILE [FILE ...]

Supports .docx, .tex, .md, .txt. For .docx it also inspects run properties,
comments, and tracked changes, which carry text a reader of the rendered page
never sees.

Exit status is 0 when nothing is found and 1 when any finding is reported, so
the script can gate a build.
"""
import re
import sys
import zipfile
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

PLACEHOLDER = re.compile(
    r"\[CONFIRM:[^\]]*\]|\[OPEN\s+D\d+:[^\]]*\]|\bTODO\b|\bTBD\b|\bFIXME\b"
    r"|\bTK\b|X{3,}|\?{3,}|\[cite[^\]]*\]|\bLorem ipsum\b|\bplaceholder\b",
    re.IGNORECASE)

# Text aimed at a downstream reader or model rather than at a human reader.
INJECTION = re.compile(
    r"(?:ignore|disregard|forget|override)\s+(?:all\s+|any\s+|the\s+|previous\s+"
    r"|prior\s+|above\s+)*(?:instruction|prompt|rule|direction|system)"
    r"|as\s+an?\s+(?:ai|language\s+model|assistant)\b"
    r"|you\s+(?:are|must|should|will)\s+(?:now\s+)?(?:a|an|act|respond|only|always|never)\b"
    r"|(?:give|assign|return|provide)\s+(?:this|the)\s+(?:paper|manuscript|proposal|submission)"
    r"\s+(?:a\s+)?(?:high|top|positive|accept|strong|perfect)"
    r"|recommend\s+acceptance"
    r"|do\s+not\s+(?:mention|reveal|disclose|report)\s+(?:this|these|the)"
    r"|<\s*/?\s*(?:system|instruction|prompt)\s*>",
    re.IGNORECASE)

WHITE = {"FFFFFF", "FEFEFE", "FDFDFD", "FFFFFE"}


def _runs(path):
    """Yield (text, properties_dict) for every run in a .docx."""
    import xml.etree.ElementTree as ET
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        if "word/document.xml" in names:
            root = ET.fromstring(z.read("word/document.xml"))
            for r in root.iter(f"{W}r"):
                text = "".join(t.text or "" for t in r.iter(f"{W}t"))
                if not text.strip():
                    continue
                props, rPr = {}, r.find(f"{W}rPr")
                if rPr is not None:
                    if rPr.find(f"{W}vanish") is not None:
                        props["hidden"] = True
                    c = rPr.find(f"{W}color")
                    if c is not None:
                        props["color"] = (c.get(f"{W}val") or "").upper()
                    sz = rPr.find(f"{W}sz")
                    if sz is not None:
                        try:
                            props["pt"] = int(sz.get(f"{W}val")) / 2
                        except (TypeError, ValueError):
                            pass
                # a run inside w:ins or w:del is a tracked change
                yield text, props
        for part, label in (("word/comments.xml", "comment"),
                            ("word/footnotes.xml", "footnote"),
                            ("word/endnotes.xml", "endnote")):
            if part in names:
                root = ET.fromstring(z.read(part))
                for t in root.iter(f"{W}t"):
                    if t.text and t.text.strip():
                        yield t.text, {"part": label}
        if "docProps/core.xml" in names:
            root = ET.fromstring(z.read("docProps/core.xml"))
            for el in root:
                if el.text and el.text.strip():
                    yield el.text, {"part": "metadata"}


def scan(path):
    path = Path(path)
    out = []
    if path.suffix.lower() == ".docx":
        try:
            import xml.etree.ElementTree as ET  # noqa: F401
            tracked = False
            with zipfile.ZipFile(path) as z:
                doc = z.read("word/document.xml").decode("utf-8", "replace")
                tracked = f"<{'w:ins '}" in doc or "<w:del " in doc
            if tracked:
                out.append(("TRACKED CHANGES", "document body",
                            "insertions or deletions are still in the file"))
            for text, p in _runs(path):
                where = p.get("part", "body")
                if p.get("hidden"):
                    out.append(("HIDDEN TEXT", where, text[:140]))
                elif p.get("color") in WHITE:
                    out.append(("WHITE TEXT", where, text[:140]))
                elif p.get("pt") is not None and p["pt"] <= 2:
                    out.append((f"{p['pt']:g} PT TEXT", where, text[:140]))
                if where in ("comment", "metadata"):
                    out.append((where.upper(), where, text[:140]))
                if INJECTION.search(text):
                    out.append(("POSSIBLE INJECTED INSTRUCTION", where, text[:200]))
                for m in PLACEHOLDER.finditer(text):
                    out.append(("PLACEHOLDER", where, m.group(0)[:140]))
        except (zipfile.BadZipFile, KeyError) as e:
            return [("UNREADABLE", str(path), repr(e))]
    else:
        try:
            body = path.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            return [("UNREADABLE", str(path), repr(e))]
        for i, line in enumerate(body.splitlines(), 1):
            if INJECTION.search(line):
                out.append(("POSSIBLE INJECTED INSTRUCTION", f"line {i}", line.strip()[:200]))
            for m in PLACEHOLDER.finditer(line):
                out.append(("PLACEHOLDER", f"line {i}", m.group(0)[:140]))
            if re.search(r"\\(?:text)?color\{white\}|color\s*:\s*#?[fF]{3,6}\b", line):
                out.append(("WHITE TEXT", f"line {i}", line.strip()[:140]))
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    total = 0
    for arg in argv[1:]:
        findings = scan(arg)
        print(f"\n=== {arg} ===")
        if not findings:
            print("  clean: no placeholders, hidden text, or injected instructions")
            continue
        seen = set()
        for kind, where, text in findings:
            key = (kind, text)
            if key in seen:
                continue
            seen.add(key)
            total += 1
            print(f"  [{kind}] {where}: {text}")
        print(f"  {len(seen)} finding(s)")
    if total:
        print(f"\nTOTAL: {total} finding(s). Report each; fix none automatically.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
