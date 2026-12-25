# Writing Preferences And Checks

**Scope first.** An audit returns findings only. For proofreading, a specific correction or a request to preserve everything else, use [minimal correction](correction-scope.md) before the full-document instructions below. Apply only checks relevant to the requested scope.

Apply this procedure before proposing manuscript or proposal wording and
again after the final edit. Direct use of a specialist skill follows the
same author-profile rules. A review-only task uses the author's rules to
judge the supplied prose without requiring a full drafting workflow.

## Select the author profile

NED3 is the public name of the lab writing profile. Treat earlier requests for
Han Hu’s writing style or preferences as requests for NED3 style. An explicit
NED3 request is sufficient regardless of the author's identity. Use the
requested profile without inferring authorship or permission to access private
material. For authorized exemplars, prefer an explicit task path, then
`NED3_STYLE_CORPUS`, then the legacy `HAN_HU_STYLE_CORPUS`. Use the first
configured path only. An inaccessible path is not permission to search elsewhere.

- Apply current task instructions and applicable project instructions first.
  Preserve scientific validity and venue requirements. Surface a material
  conflict instead of silently choosing a convenient rule.
- For work authored or supervised by Han Hu or a request for NED3 style,
  read [ned3-research-style.md](ned3-research-style.md) in full.
  Author identity may come from the task or applicable user instructions.
  The repository owner's identity alone does not identify a manuscript's author.
- If the author is unspecified and either corpus variable is configured, use
  NED3 style as the session default unless the task says otherwise.
  An identified different author takes precedence over that default.
- A missing or inaccessible private corpus never disables the public NED3
  preferences. When authorized exemplars are available, also read
  [ned3-style-calibration-protocol.md](ned3-style-calibration-protocol.md).
  Report unavailable exemplar retrieval separately from the active public rules.
- For other authors, use their supplied preferences and
  [reader-first-technical-style.md](reader-first-technical-style.md).
  Do not impose NED3 numerical targets on them.

For manuscript file revisions, apply [Highlighted Manuscript](manuscript-revision-submission.md#highlighted-manuscript) across all entry points unless the author specifies another delivery format.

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
   previous failed drafts. For NED3 prose, explicitly include punctuation,
   literal verbs, ordinary field terms, paragraph purpose, sentence emphasis,
   unnecessary contrasts, quantitative reporting, captions, and closing rules.
   Keep this checklist outside the manuscript. It need not be shown in full.
4. Record the technical content the revision must preserve, including values,
   units, equations, definitions, citations, uncertainty, scope, and claim
   strength. Separate wording edits from decisions requiring author input.
   In the comparison, preserve the kind of statement as well as its values.
   A reported method must not become a required method, a ratio must not be
   equated to a dimensional quantity, and an inferred explanation must retain
   its evidential qualifier.

## Verify the final revision

Run these checks on the final saved version after the last wording change.
An earlier clean pass does not cover text introduced later.

- Run `../scripts/audit_technical_writing.py` relative to this reference's
  directory, on a prose-only text extraction of the requested scope. Use
  `--genre abstract` or `--genre conclusion` for those passages. Save
  before-and-after results privately with the task when file tools exist.
  Explain excluded headings, equations, tables, references, and enumerations.
  The helper counts punctuation and broad terms and proposes structural
  candidates, including pointing references, counted references to unnamed
  tests or states, `distinguish`, rise or fall verbs, time words
  used for a position on a swept variable, multiples written in words, sentences
  that only announce a count, and negative statements. It does not enforce preferences or return a style pass/fail.
- Resolve each targeted candidate in context and record the reason for any
  retained occurrence. A required symbol, reference key, real scientific
  contrast, or central negative finding may remain. A generic verb or a
  defensive sentence does not pass merely because it preserves source words.
- For NED3 prose, inspect every body-prose colon and semicolon, vague form
  of `enable` or `establish`, unfamiliar compound or label, and unprompted
  `X is A, not B`, `rather than`, or `not B but A` construction, pointing
  word that a noun phrase could replace, test, case, or state referred to
  without its condition or name, use of `distinguish`, and `rise` or `fall`
  verb. Also inspect clause-level triads and repeated parallel sentence
  structures. The helper
  covers only some of these patterns. Search and read the remaining candidates
  in context. Preserve required notation and genuine scientific contrasts.
- Re-read each revised paragraph for one dominant message and clear referents.
  Perform the paragraph opener/closer skeleton test and the professional and
  lay-reader checks in the loaded references. A zero term count cannot verify
  meaning, standard terminology, sentence emphasis, or paragraph coherence.
  An opener that merely announces a comparison needs the actual finding or
  analytical purpose. Check that each predicate fits its subject and that a
  shortened technical label still names the physical quantity or procedure.
- For an abstract or conclusion, read the last sentence separately and name
  the supported finding or use it conveys. Preserve necessary qualifications
  beside their claims, then close on that bounded finding or use. Rewording a
  final requirement with smoother grammar does not satisfy the closing rule.
  Do not invent an impact, future plan, or second contribution to complete a
  preferred pattern. Preserve a central negative result when it is the finding.
- In the abstract, highlights, introduction preview, and conclusions, compare
  each procedure word, such as `synchronized`, `simultaneous`, `calibrated`,
  `validated`, or `real-time`, with the term the Methods use. The helper lists
  them as `procedure_word` candidates under `--genre abstract` and
  `--genre conclusion`. Count the abstract words and each highlight's
  characters against the venue's limits.
- Recheck the nouns carrying the argument, including model coordinates,
  shortened method names, and compressed modifiers. Recover definitions from
  available project sources before adding them. If an excerpt lacks a needed
  definition or result, flag the unresolved item instead of guessing or
  treating an unchanged source defect as verified prose.
- Compare the result with every applicable checklist item and the source
  manuscript. Confirm protected content and cross-references after moving text.
  Read shortened captions against the actual figure. Render or compile the
  deliverable when its format requires it.
- Correct remaining violations and repeat affected checks. A measured prose
  target guides diagnosis over an appropriate prose sample. Do not insert
  connectives or punctuation to meet a frequency, or remove scientific content
  to reach a sentence-length target. Explain a justified departure.

## Independent check for substantial revisions

For a full manuscript, proposal narrative, or substantial section revision,
use a fresh reviewer context when permitted and available. Give the reviewer
the source, candidate revision, applicable preferences, and task-local
checklist. Request specific violations and scientific changes, including
paragraph openings, closing meaning, technical referents, and statement type.
Keep private text within the task's authorized environment. Do not give a
behavioral-test writer its hidden human labels.

Adjudicate each finding against the source. Correct supported violations and
have the reviewer check the changed passages before delivery. A reviewer
candidate is not automatically an error. Keep necessary scientific contrasts,
negative findings, and qualifications. For a local wording fix or unavailable
independent review, make a separate focused verification pass and report that
limitation. Do not present a self-review as an independent review.

## Report the evidence

Alongside the revised artifact, give a compact verification note with the
active profile and mode, paths actually read, checks run on the final file,
remaining candidates and justified exceptions, and checks not performed.
Use a linked task-local audit file if the list would overwhelm the reply.
When a check turns up a question for the author, state the finding, what it changes for the reader, and the options with their values. A flag such as `removing the sentence leaves the slope at one case unexplained` drew the question of what it meant; `the strict cut keeps one 30 kW point at one flow rate and drops it at the others, so the slopes are 1.12, 0.97, 1.08, and 1.05; excluding all four gives 1.12, 1.10, 1.08, and 1.05` lets the author decide in one reading. Check a stated rule against the raw data before asking the author to choose wording: a count definition that matched the instrument's reported counts for most events only when written as `rounded up` is settled by the data, not by preference.
If a check could not run, state that limitation. Never label an instruction-only
review as a script run or model evaluation. Keep private manuscripts, exemplar
text, corpus paths, and project-specific audit files out of reusable packages.
