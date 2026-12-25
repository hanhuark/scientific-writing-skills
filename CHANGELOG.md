# Changelog

## Unreleased

### Added

- NED3 rules for clear references and word choice (synthetic examples):
  - a test, case, or state is referred to by its condition or a descriptive
    name, not by a label such as `the other two tests` or `the first state`;
  - `identify`, or the difference itself, replaces `distinguish`.
- `counted_reference` and `distinguish_verb` candidates in
  `audit_technical_writing.py`, with synthetic tests.
- NED3 rules from two language-revision rounds of one manuscript
  (synthetic examples):
  - a sentence that only announces a count is fused with the definitions it
    introduces, and general nouns such as `events` give way to the named event,
    quantity, and value;
  - an image or signal metric is named for its calculation after a search for
    published names, with what it represents stated later; a rename covers only
    the term the author named and extends to the released data and code;
  - the abstract opens with importance, difficulty, and response, and a
    literature paragraph runs from theme to key references to gap;
  - an advantage is credited to the right object, and the purpose of an
    analysis is stated so that a check is not read as the goal;
  - abstracts, results, and conclusions hold to the central message;
  - every negative statement is read against the defensive-sentence test, and
    `could not be done` is written only for something that was tried;
  - printed coefficients are checked against the defined statistic and range.
- `count_announcement` and `negative_statement` candidates in
  `audit_technical_writing.py`, with synthetic tests.
- The standard for defensive sentences, with its reason, a before/after example,
  a test that separates a scope from a defense, and a note for mentoring:
  readers question the claims a paper makes, so a sentence that limits an
  unmade claim is deleted and an overstated claim is corrected. Guidance that
  asked authors to write what the evidence does not separate or establish was
  changed to match.
- A section on patterns from one manuscript followed from the AI draft to the
  submitted file, checked against ten other manuscripts by the group
  (synthetic examples): conditions first, relations stated as trends, positions
  on a swept variable stated by value, multiples written as numbers, one
  quantity per list, quantities as the subject of their definitions, one tense
  per kind of statement, citations grouped by purpose, gaps stated by their
  consequence, and `outperforms` replaced by the quantity and the test set.
- Rules to keep Methods parameters when a passage is shortened, to name the
  measured quantity instead of an umbrella noun, to write camera frame rates in
  `fps`, to return an author's proposed sentence with the smallest change, and
  to undo later edits that reversed the author's own wording.
- `sweep_position` and `multiple_wording` candidates in
  `audit_technical_writing.py`.
- Han Hu preferences and checks from a pre-submission revision that went
  through author, Claude, and Codex rounds (synthetic examples):
  - section titles that name the experiments as the study's own work, and
    titles whose head noun is the physical phenomenon;
  - procedure words (`synchronized`, `calibrated`, `validated`,
    `simultaneous`, `real-time`) used at the level the Methods support and
    worded the same in every section; a claim rewritten when its unsourced
    bound is cut;
  - a calibration stated in one sentence, with the procedure in the code and
    the data README and an unconfirmed reference feature kept flagged;
  - highlights written without limitations, sample sizes, or processing
    settings;
  - counts defined by their counting rule, data splits described by their
    shared sources, statistics and windows defined by what they compute;
  - `the largest` qualified as absolute or relative, and decreases stated as
    percentages;
  - states named by physical condition, not by the control setting;
  - error bars defined once in the Methods, with the population of each
    quantity;
  - the first person kept to a minimum, replacing the earlier allowance for
    `we` in purpose openers.
- `manuscript-revision-submission.md`:
  - a Correction-Driven Revisions section: only the sentences a correction
    touches change, other edits go to the author as paste-ready text, and
    Overleaf edits are given as find-and-replace pairs whose find strings are
    checked to occur once;
  - the venue guide read when the journal is chosen, with the abstract and
    highlight counts recorded every round;
  - required statements and the corresponding author settled before
    submission;
  - the data record compared with the paper field by field, citing the
    matching version;
  - checks for pasted duplicates, truncated sentences, mismatched symbol
    decoration, and references left behind by a cut.
- A Paper And Record Agreement section in `data-provenance-and-release.md`;
  re-derived statements after a recompute in
  `result-change-and-construct-audit.md`; caption letter checks after panel
  edits; LaTeX range, unit, and spacing typography.
- A `procedure_word` review candidate in `audit_technical_writing.py` for
  abstracts and conclusions, with a synthetic test.

### Fixed

- `audit_technical_writing.py` counted `5.2` as two words and `W/cm^2` as
  three, which overstated sentence length in number-dense text. Each now counts
  as one word.

### Changed

- Release statements belong in the Data availability section. The earlier rule
  asked for them in the closing and allowed them as highlights.
- Highlights tell the short story of the paper, starting with what was combined
  and the named method. A number is needed only where the number is the finding.
- Captions take the author's short form. Encodings and uncertainty statements
  appear only when neither the legend nor the Methods gives them.
- Measured prose targets are ranges from two revised manuscripts.
- `since` is no longer recommended as a routine replacement for `because`.
- An introduction opener that names the applications ("plays a critical role
  in the thermal management of ...") is no longer treated as filler.
- The example of a sourced image scale in `han-hu-research-style.md` now
  requires the measured edges to be confirmed as the physical surfaces. The
  old example was a case where they were not.

- Han Hu preferences from a final-round manuscript revision:
  - every value needs a source a reviewer could be shown (a reference, the
    raw data, or the paper's analysis), and a value without one is removed;
    search the project, photographs and instrument exports included, before
    removing;
  - measured mean conditions, to one decimal, replace nominal set points in
    the text and every figure legend, and ratios built on nominal values are
    recomputed;
  - only the analyzed set is reported, without explaining recordings left
    out;
  - one value per quantity and condition across sections, with a measured
    state value preferred over an interpolation;
  - fit-range cuts applied at the nominal level, alike for every case;
  - a comma in every number of 1,000 or more, except years, product names,
    standards, grant numbers, and page and figure numbers;
  - `set` replaced by the relation it stands for (`determined by`,
    `limited by`, `depends on`);
  - whole trends described in the abstract, highlights, and conclusions, and
    physical values given instead of counted analysis steps;
  - literature ranges taken from the cited values, and introductions that
    raise no question the paper cannot answer.
- Figures are relabeled only through their scripts, after a rebuild shown to
  be pixel-identical to the paper's version.
- A changes-only PDF against the last delivered round joins the clean, red,
  and tracked PDFs when the author reviews round after round.
- The final submission check runs as two independent passes, science and
  package, and searches every layer for hidden text; the Overleaf package
  is compiled from a clean extract and its README sizes are regenerated.
- Questions to the author state the finding, its consequence, and the
  options with their values; stated rules are checked against raw data
  first.
- Reported means are rounded once from full precision; derived ratios and
  differences reproduce from the printed values; a named check carries its
  result; symbols on figures are in the nomenclature.
- Red-versus-clean page breaks: `\leavevmode` before paragraphs that open
  with marked text, and no line break inside `\DIFadd` before a display.
- The production README is generated from the package, figure files carry
  their printed numbers, and highlights ship as plain text too.
- `set_verb` and `thousands_separator` review candidates in
  `audit_technical_writing.py`, with synthetic tests.
- Clean, red, and tracked PDFs are the default deliverable for every change to a LaTeX manuscript, with the marked source and a change log.
- Citation and structure audit additions:
  - citation order checked in the compiled PDF;
  - compressed citation ranges checked for their en dash, which `elsarticle` with bitmap fonts drops (fixed by `lmodern`);
  - every numbered equation cited;
  - abbreviations defined at their first use in the text, and unused abbreviations and nomenclature symbols removed;
  - bibliography entries checked against DOI records and in the rendered list.
- The red-versus-clean word comparison ignores line numbers and end-of-line hyphenation.
- Revising mode opens each unit on its role, in three levels: the paper's
  central message and specific claims, the claim the unit supports and how,
  and what makes the unit necessary. An earlier analysis choice that creates
  the need is questioned before the unit is revised. A unit that supports no
  claim is cut, moved to the supplement, or sent back to that choice before
  any wording work.
- Han Hu preferences from a full-manuscript revision round: name the
  referent instead of pointing with `this`, `these`, `those`, `such`, `each`,
  or `whose`; use `increase` and `decrease` in place of `rise` and `fall`;
  keep reproduction detail in the Methods and tie every Results sentence to
  the paragraph's message. Also patterns from the author's direct edits:
  comparisons anchored to reference values, ranges named by their limits,
  of-phrases in place of stacked modifiers, and Methods that list what is
  recorded and say what is used.
- Author direct-edit rounds: diff the returned version, treat the author's
  changes as final, flag instead of restoring deletions, apply the stated
  rules to untouched text, run asserted replacements with a generated log,
  verify numbers, citations, labels, and figure numbers against the compiled
  PDF, and deliver clean, red, and tracked PDFs.
- Red latexdiff versions with hidden deletions, checked word for word against
  the clean PDF, including the `\DIFaddend` swallowed-space case.
- Corpus protocol for adding an author direct-edit round, with the origin of
  every changed span traced and recorded.
- `pointing_reference` and `rise_fall` review candidates in
  `audit_technical_writing.py`, with synthetic tests. Both are advisory.

## 0.5.2 - 2026-12-11

### Fixed

- Check technical referents, paragraph openings, closing meaning, and the
  distinction between a reported method and a methodological requirement.
- Restrict future-work templates to author-supplied plans and preserve the
  evidence boundary when closing on a supported scientific finding or use.
- Use the canonical editorial helper from the repository command, preventing
  drift between repository and installed-skill behavior.
- Emit UTF-8 from the editorial CLI under legacy Windows encodings.

### Added

- Located punctuation, broad-verb, and contrast candidates, plus optional
  abstract/conclusion closing candidates. All remain advisory.
- Independent verification of substantial revisions when available, with
  supported corrections checked before delivery.
- Synthetic regression tests for the helper, its entry points, and UTF-8 output.

## 0.5.1 - 2026-12-11

### Fixed

- Apply public Han Hu preferences to authored or supervised work independently
  of private-corpus availability, including direct specialist entry points.
- Require a shared preference preflight and final verification note with actual
  reference reads, completed checks, exceptions, and unavailable checks.
- Make mode-reference reads explicit and align older intake instructions with
  the selected mode. Preserve explicit language-only and no-question requests.
- Review repeated parallel claims through sentence emphasis and use prose
  metrics diagnostically without adding constructions to meet a frequency.

### Added

- A writing-workflow map explaining required and conditional references and
  the limits of installation checks and model compliance claims.

## 0.5.0 - 2026-12-11

### Added

- Shared workspace discovery adapters for Antigravity and Cursor, linked to
  the five canonical skill packages.
- A compact MorphMind specialist profile and host integration instructions.
- Adapter synchronization checks, regression tests, GitHub Actions validation,
  and an installation/discovery issue form.

### Changed

- Replaced the paragraph demonstration with an independently constructed
  example of tangled prose, coined labels, repetitive clauses, and an
  unnecessary contrast. The revision reports the physical finding directly.
- Kept the evidence checks in review notes and preserved all numerical inputs.

## 0.4.0 - 2026-12-11

### Breaking changes

- Renamed the plugin and coordinator skill to `scientific-writing` and moved
  the coordinator package to `skills/scientific-writing/`.
- Replaced the legacy command prefixes with short names under
  `/scientific-writing:`. The reviewer command is now `reviewer-loop`, distinct
  from the specialist skill name.
- Updated active references, prompts, examples, and installation instructions.
  No legacy command aliases or automatic plugin-rename rules are included.

### Added

- A [migration guide](docs/MIGRATION.md) with all fifteen command mappings and
  plugin, skills-only, and local-clone replacement instructions.
- Coordinator UI metadata for discovery as Scientific Writing.

Scientific guidance, example data, and helper behavior are unchanged by this
pre-1.0 interface migration. The 0.3.0 notes below describe that historical version.

## 0.3.0 - 2026-12-10

### Added

- A Claude marketplace catalog and installation/update instructions.
- Three synthetic worked examples: paragraph revision, figure discussion, and
  a reviewer response with first-order uncertainty propagation.
- Inputs, copyable prompts, illustrative outputs, and review criteria for each example.

### Changed

- Public project name to Scientific Writing Skills and repository URLs to
  `hanhuark/scientific-writing-skills`.
- README organized around installation, a first task, and inspectable examples.
- Existing plugin, skill, and command identifiers retained for compatibility.
