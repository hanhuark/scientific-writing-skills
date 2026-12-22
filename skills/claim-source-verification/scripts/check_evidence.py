"""Check ledger completeness and the identity of locally reviewed evidence."""
import argparse
import csv
import hashlib
import json
from datetime import date
from pathlib import Path

REQUIRED = ("claim_id artifact_location claim_text claim_type evidence_class source_id "
            "applicability verification_state verification_date version reason").split()


def records(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        names = reader.fieldnames or []
        fields = set(REQUIRED + ["exact_locator", "source_file", "sha256", "caveat"])
        if fields.difference(names) or len(names) != len(set(names)):
            raise ValueError(f"{path}: missing or duplicate columns")
        ledger = {}
        for row in reader:
            if None in row or None in row.values() or any(not row[f].strip() for f in REQUIRED):
                raise ValueError(f"{path}:{reader.line_num}: incomplete record")
            row = {k: v.strip() for k, v in row.items()}
            date.fromisoformat(row["verification_date"])
            if row["claim_id"] in ledger:
                raise ValueError("duplicate claim–source pair ID")
            ledger[row["claim_id"]] = row
        if not ledger:
            raise ValueError("empty ledger")
        return ledger


def check(ledger, root, before=None):
    current = records(ledger)
    old = records(before) if before else {}
    root = root.resolve()
    cache = {}
    findings = {}
    for key, row in current.items():
        problems = []
        state = row["verification_state"]
        if state not in {"direct", "partial", "unsupported", "conflict", "unavailable"}:
            raise ValueError(f"{key}: invalid support state")
        if state != "direct":
            problems.append(state)
        if state != "unavailable":
            if not row["exact_locator"]:
                problems.append("missing locator")
            path = (root / row["source_file"]).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                problems.append("missing or out-of-scope source")
            else:
                if path not in cache:
                    digest = hashlib.sha256()
                    with path.open("rb") as stream:
                        for block in iter(lambda: stream.read(1024 * 1024), b""):
                            digest.update(block)
                    cache[path] = digest.hexdigest()
                if cache[path] != row["sha256"].lower():
                    problems.append("source hash mismatch")
        if before and old.get(key) != row:
            problems.append("changed" if key in old else "added")
        if problems:
            findings[key] = problems
    for key in sorted(old.keys() - current.keys()):
        findings[key] = ["removed"]
    return findings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--before", type=Path)
    try:
        findings = check(**vars(parser.parse_args()))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(findings, indent=2))
    raise SystemExit(int(bool(findings)))
