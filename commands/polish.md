---
description: Polishing mode. Apply every stored writing preference to a document or section, fix typos, inconsistencies, placeholders, and hidden text, measure the prose against the active targets, and return a finished updated version without interviewing the author.
---

# Polish A Research Document

Use `scientific-writing` in **polishing mode**. Read
`references/polishing-mode.md` and follow it. Do not ask the mode question:
this command names the mode.

Argument: the document, or the section of it, to polish. With no argument,
polish the whole document.

For an explicit minimal pass, proofreading or a targeted correction, follow
`references/correction-scope.md` instead of the comprehensive pass below.

1. Load every preference before opening the document: intake and defaults,
   reader-first style, the author style selected by
   `references/writing-preferences-and-checks.md` even without a private corpus, the
   document-type reference, and the anti-formulaic reference. Read them in
   full and write out the rules that constrain this document, numeric targets
   included. Say in one line which author style is active.
2. Run the mechanical pass: typos, placeholders, hidden and injected text,
   numbers, units, symbols, cross-references, citations, and consistency of
   names across every file in the package. Run
   `scripts/scan_document_hygiene.py` on the document.
3. Run the style pass. Colon clauses and semicolon chains are one rule, not
   two. Convert embedded questions after a verb into noun phrases. Name bare
   pronoun subjects. Absorb short sentences that only generalize. Give
   genuine enumerations clear markers. Give parallel claims a dominant finding
   and supporting evidence instead of adding generic transitions. Never fix a
   long sentence by chopping it into short ones.
4. Run the reader-perspective pass, both seats, per
   `references/reader-perspective-review.md`. The professional seat catches
   what only the authors can read; the layman seat checks that the opening
   says what the work is for, why it is hard, and what difference it makes.
5. Run the claim and evidence pass. Preserve evidence class, claim strength,
   physical meaning, and statement type. A reported method must not become a
   requirement. Change a vague verb to a precise one without strengthening
   the claim. Invent nothing.
6. Run the quantitative reporting pass. Counts of what the analysis processed
   belong in the methods as a sample size. A value fixed by an analysis window
   is stated once, where it is measured. Every correlation coefficient sits
   behind a statement of what it means, and per-case lists compress to a range
   plus the reading. Do not re-list a correlation matrix the figure prints.
7. Run the closing pass. The final sentence is not a requirement, a validation
   step, or a limitation. The closing names what the work is, what it offers,
   and any author-supplied future direction, in sentences that stand without
   the paragraphs above them. Preserve scope and a central negative finding.
   Do not invent a plan or contribution to fill a closing pattern.
8. Run `scripts/audit_technical_writing.py` and compare with the active
   Measured Prose Targets, measuring prose with marked enumerations excluded.
   Use `--genre abstract` or `--genre conclusion` for those passages. Review
   each targeted candidate in context. Use metrics diagnostically and explain
   justified departures without adding constructions to meet a frequency.
9. Verify the rendered output, not the source, for page limits, figure
   placement, and flagged-text colour.
10. Preserve the original. For manuscript changes, follow the three-version default in [manuscript delivery](../skills/scientific-writing/references/manuscript-revision-submission.md#highlighted-manuscript).
    For a substantial revision, complete the independent review and correction
    check in `references/writing-preferences-and-checks.md` when available.
    Run affected checks on the final saved text after the last edit.

Finish the whole document or the named section before reporting. Do not stop
at the first author decision; flag it and continue.

Expected output:

- the requested output, including the manuscript versions when applicable
- fixed defects, grouped by kind, with counts
- before-and-after prose metrics against the active targets
- flagged but not fixed: placeholders, cross-file inconsistencies, hidden-text
  findings, each with its location and what would resolve it
- author decisions encountered, with a note naming revising mode where one
  blocks a responsible edit
