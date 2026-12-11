---
description: Revise an existing technical manuscript in Han Hu manuscript mode while preserving scientific evidence, figures, values, citations, and claim boundaries.
---

# Han Hu Manuscript Revision

> **Shortcut.** This command presets **polishing mode** for manuscript, Han Hu style. It is equivalent to `/scientific-writing:polish` with that document type, and skips the mode question. See `skills/scientific-writing/SKILL.md`.

Use `scientific-writing` in Han Hu manuscript mode.

1. Inspect the current manuscript source, figures and captions, tables, equations, cited evidence, reviewer comments, and available data before editing.
2. Read `han-hu-research-style.md`, `paper-writing-style.md`, `manuscript-revision-submission.md`, and `han-hu-style-calibration-protocol.md`. Locate the private corpus through the `HAN_HU_STYLE_CORPUS` environment variable.
3. When the authorized corpus is accessible, retrieve two to four excerpts matched to the section's genre and rhetorical function. Prefer accepted or author-approved after-text and preserve each exemplar's evidence status. Otherwise apply the public style and report unavailable exemplar retrieval.
4. Diagnose paragraph logic, physical framing, figure roles, claim strength, definitions, conditions, evidence boundaries, redundancy, and reader clarity before sentence-level polishing.
5. For abstracts, introductions, and conclusions, check that the narrative separates the existing gap from the work's actual contribution. State the consequence of the gap, what the work does with its data or model, what it finds, and how the finding should be used. Do not let a known limitation become the manuscript's main conclusion.
6. Correct substantive problems through analysis, evidence, definitions, or explicit limitations where required. Do not merely weaken prose to hide a validity gap.
7. Preserve values, units, equations, citations, sample sizes, uncertainty statements, definitions, and evidence class. Flag any proposed change that would alter them.
8. Run `scripts/audit_technical_writing.py` on the prose and compare the mean sentence length and construction rates with the Measured Prose Targets in `han-hu-research-style.md`. Revise until they are close.
9. Complete `references/writing-preferences-and-checks.md`. Return the revised text, a change log separating substantive corrections from style edits, unresolved blockers, and a style-deviation audit.

Expected output:

- revised manuscript text
- substantive-versus-style change log
- unresolved technical or evidence blockers
- reader-clarity and narrative audit for abstracts, introductions, or conclusions
- prose metrics compared with the Measured Prose Targets
- style-deviation audit
