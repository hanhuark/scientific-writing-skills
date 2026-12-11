# Writing Preferences And Checks

Apply this procedure before proposing manuscript or proposal wording and
again after the final edit. Direct use of a specialist skill follows the
same author-profile rules. A review-only task uses the author's rules to
judge the supplied prose without requiring a full drafting workflow.

## Select the author profile

- Apply current task instructions and applicable project instructions first.
  Preserve scientific validity and venue requirements. Surface a material
  conflict instead of silently choosing a convenient rule.
- For work authored or supervised by Han Hu, or an explicit request for his
  style, read [han-hu-research-style.md](han-hu-research-style.md) in full.
  Author identity may come from the task or applicable user instructions.
  The repository owner's identity alone does not identify a manuscript's author.
- If the author is unspecified and `HAN_HU_STYLE_CORPUS` is configured, use
  Han Hu style as the session default unless the task says otherwise.
  An identified different author takes precedence over that default.
- A missing or inaccessible private corpus never disables the public Han Hu
  preferences. When authorized exemplars are available, also read
  [han-hu-style-calibration-protocol.md](han-hu-style-calibration-protocol.md).
  Report unavailable exemplar retrieval separately from the active public rules.
- For other authors, use their supplied preferences and
  [reader-first-technical-style.md](reader-first-technical-style.md).
  Do not impose Han Hu's personal numerical targets on them.

## Preflight before wording

1. Follow the coordinator's mode selection for a drafting or editing task.
   Explicit review-only, citation-only, or budget-calculation requests retain
   their narrower scope. Do not turn a style check into an author interview.
2. Read the applicable references fully, using additional bounded reads if
   tool output is truncated. A search hit or heading list is insufficient.
   Record the actual paths read, active profile, selected mode, and any
   unavailable reference. Never claim a reference was read from its filename.
3. Keep a short task-local checklist mapping each applicable preference to
   its source and verification method. Include narrow rules added after
   previous failed drafts. For Han Hu prose, explicitly include punctuation,
   literal verbs, ordinary field terms, paragraph purpose, sentence emphasis,
   unnecessary contrasts, quantitative reporting, captions, and closing rules.
   Keep this checklist outside the manuscript. It need not be shown in full.
4. Record the technical content the revision must preserve, including values,
   units, equations, definitions, citations, uncertainty, scope, and claim
   strength. Separate wording edits from decisions requiring author input.

## Verify the final revision

Run these checks on the final saved version after the last wording change.
An earlier clean pass does not cover text introduced later.

- Run `../scripts/audit_technical_writing.py` relative to this reference's
  directory, on a prose-only text extraction of the requested scope. Save
  before-and-after results privately with the task when file tools exist.
  Explain excluded headings, equations, tables, references, and enumerations.
  The helper counts punctuation and broad terms and proposes structural
  candidates. It does not enforce preferences or return a style pass/fail.
- For Han Hu prose, inspect every body-prose colon and semicolon, vague form
  of `enable` or `establish`, unfamiliar compound or label, and unprompted
  `X is A, not B`, `rather than`, or `not B but A` construction. Also inspect
  clause-level triads and repeated parallel sentence structures. The helper
  covers only some of these patterns. Search and read the remaining candidates
  in context. Preserve required notation and genuine scientific contrasts.
- Re-read each revised paragraph for one dominant message and clear referents.
  Perform the paragraph opener/closer skeleton test and the professional and
  lay-reader checks in the loaded references. A zero term count cannot verify
  meaning, standard terminology, sentence emphasis, or paragraph coherence.
- Compare the result with every applicable checklist item and the source
  manuscript. Confirm protected content and cross-references after moving text.
  Read shortened captions against the actual figure. Render or compile the
  deliverable when its format requires it.
- Correct remaining violations and repeat affected checks. A measured prose
  target guides diagnosis over an appropriate prose sample. Do not insert
  connectives or punctuation to meet a frequency, or remove scientific content
  to reach a sentence-length target. Explain a justified departure.

## Report the evidence

Alongside the revised artifact, give a compact verification note with the
active profile and mode, paths actually read, checks run on the final file,
remaining candidates and justified exceptions, and checks not performed.
Use a linked task-local audit file if the list would overwhelm the reply.
If a check could not run, state that limitation. Never label an instruction-only
review as a script run or model evaluation. Keep private manuscripts, exemplar
text, corpus paths, and project-specific audit files out of reusable packages.
