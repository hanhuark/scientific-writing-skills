---
name: claim-source-verification
description: Verify whether a cited source supports a specific scientific statement, experimental condition or interpretation. Recheck evidence after changes to a claim or source version.
---

# Claim source verification

Use this package's local entry point when the writing coordinator selects it. A third-party skill may have the same name.

1. Split compound claims into checkable propositions. Preserve the author’s wording, negation, magnitude, population, regime, limitations and level of evidence. Give each claim–source pair a stable ID. Keep references to separate sources in separate rows.
2. Check identity, publication status and corrections independently of evidentiary support. Read the relevant passage, methods and qualifiers in the authorized original. Record an exact page, figure, section or table, version, access date and a concise support reason. Search results and DOI metadata only establish discovery or identity.
3. Assign **direct**, **partial**, **conflict**, **unsupported** or **unavailable**. A different test regime can make support partial even when the reported number agrees. Distinguish inaccessible evidence from an accessible source that omits the requested information. Keep conflicting sources separate. For consequential claims, test the strongest alternative reading and document what would change the conclusion.
4. Return an annotated ledger, targeted questions, and any proposed correction separately. Preserve unresolved scientific decisions for the author. Recheck after changing a sentence, reference assignment or source version.

## Local review

The [example](assets/evidence.csv) extends the coordinator's claim ledger with source file, SHA-256, version and reason. Use the shared ledger columns unchanged. Keep checksums and source files private. For unavailable sources leave the file, locator and checksum blank and record why. When local files are authorized, run `python scripts/check_evidence.py reviewed.csv --root evidence --before prior.csv`. Omit the prior ledger for initial review. Compare the reviewed snapshot to current claim text and source identity. Exit 1 means review required, 2 invalid input. The checker verifies records and bytes. Only reading the source can establish support.

For paired numerical results, read the [result binding example](assets/result-bindings-v1.csv). Join by stable claim ID, examine any changed calibration, scope or uncertainty, and request the engineering verification report where needed. Keep reference identity and numeric agreement separate from support.
