"""Score paired local revisions without exporting text or author identifiers."""
import argparse
import csv
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path


def tokens(text):
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\\(?:cite\w*|ref)\{[^}]*\}|\[[0-9, –\-]+\]", " ", text)
    return re.findall(r"[a-zα-ω]+|[0-9]+(?:[.,][0-9]+)*", text.lower())


def similarity(x, y):
    # Each bit records a unit increase in the longest-common-subsequence row.
    positions = {}
    for j, token in enumerate(y):
        positions[token] = positions.get(token, 0) | (1 << j)
    row = 0
    for token in x:
        union = row | positions.get(token, 0)
        row = union & ~(union - ((row << 1) | 1))
    return 200 * row.bit_count() / (len(x) + len(y))


def edits(x, y):
    before, after = (Counter(zip(s, s[1:])) for s in (x, y))
    return Counter({(sign, pair): n for sign, change in
                    [("+", after - before), ("-", before - after)] for pair, n in change.items()})


def score(draft, human, candidate):
    x, y, z = map(tokens, (draft, human, candidate))
    if not all((x, y, z)):
        raise ValueError("No supported tokens in a passage")
    a, b = edits(x, y), edits(x, z)
    agreement = 200 * sum((a & b).values()) / (sum(a.values()) + sum(b.values()) or 1)
    overlap = similarity(y, z)
    return overlap, overlap - similarity(x, y), 100 - similarity(x, z), agreement


def evaluate(paths):
    files = [json.loads(p.read_text(encoding="utf-8-sig")) for p in paths]
    if not all(isinstance(d, dict) and d and all(isinstance(v, str) for v in d.values())
               and d.keys() == files[0].keys() for d in files):
        raise ValueError("Expected nonempty objects with matching IDs and string passages")
    for i, candidate in enumerate(files[2:], 1):
        rows = [score(files[0][k], files[1][k], candidate[k]) for k in sorted(candidate)]
        yield [i, len(rows), *(round(sum(col) / len(rows), 3) for col in zip(*rows))]


if __name__ == "__main__":
    import sys
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("human", type=Path)
    parser.add_argument("candidates", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        rows = list(evaluate([args.draft, args.human, *args.candidates]))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["candidate", "passages", "similarity", "gain", "change", "edit_f1"])
    writer.writerows(rows)
