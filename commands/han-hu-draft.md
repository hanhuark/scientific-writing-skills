---
description: Draft a technical manuscript section in Han Hu manuscript mode using the private calibrated style corpus and evidence-preserving engineering workflow.
---

# Han Hu Manuscript Draft

> **Shortcut.** This command presets **revising mode** for manuscript, Han Hu style. It is equivalent to `/scientific-writing:revise` with that document type, and skips the mode question. See `skills/scientific-writing/SKILL.md`.

Use `scientific-writing` in Han Hu manuscript mode.

1. Identify the requested section, manuscript title, journal, audience, supplied source files, figures, data, equations, and citations.
2. Read `han-hu-research-style.md`, `paper-writing-style.md`, and `han-hu-style-calibration-protocol.md`. Locate the private corpus through the `HAN_HU_STYLE_CORPUS` environment variable.
3. When the authorized corpus is accessible, retrieve two to four excerpts matched to the requested genre and rhetorical function. Prefer accepted or author-approved after-text and preserve each exemplar's evidence status. Otherwise apply the public style and report unavailable exemplar retrieval.
4. Draft from the current project evidence, not from the corpus. Start with the engineering problem and mechanism before AI, software, or data infrastructure.
5. For abstracts, introductions, and conclusions, audit the narrative before sentence-level polishing: state the problem, the specific gap and consequence, what the work does, its main finding, its bounded implication, and the evidence still needed. Do not treat data integration alone or a known limitation as the contribution.
6. Preserve all supplied values, units, definitions, citations, evidence classes, and claim ceilings. Do not invent a result, mechanism, citation, validation, or approval state.
7. Run `scripts/audit_technical_writing.py` on the prose and compare the mean sentence length and construction rates with the Measured Prose Targets in `han-hu-research-style.md`. Revise until they are close.
8. Complete `references/writing-preferences-and-checks.md`. Return the draft, a claim-boundary note, and a style-deviation audit naming any exemplar IDs used, their evidence status, any necessary journal departure, and the smallest unresolved evidence need.

Expected output:

- publication-ready draft text for the requested section
- evidence and claim-boundary note
- reader-clarity and narrative audit for abstracts, introductions, or conclusions
- prose metrics compared with the Measured Prose Targets
- style-deviation audit
