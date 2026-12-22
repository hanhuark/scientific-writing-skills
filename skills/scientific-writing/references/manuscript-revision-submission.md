# Manuscript Revision And Submission

Use this reference for reviewer/editor revisions, response documents, highlighted manuscripts, clean/marked comparisons, Overleaf source packages, and submission-packet audits.

## Preserve Technical Meaning

Before substantive editing, record the technical invariants that must not change silently:

- variables, equations, sign conventions, units, and system boundaries;
- geometry, operating conditions, boundary/initial conditions, and property states;
- dataset identity, sample size, splits, exclusions, and uncertainty definition;
- measured, simulated, derived, assumed, or proposed status;
- claim strength, limitations, citations, figures, tables, and permissions.

After editing, compare these invariants. Use [result-change-and-construct-audit.md](result-change-and-construct-audit.md) when a result or definition changes materially.

## Reviewer Response

Treat the response document as the reviewer's roadmap. Repeat every comment, answer directly and respectfully, describe the scientific diagnosis and action, identify the location, and state any unresolved evidence need. Apply the reviewer-response practices in [reader-first-technical-style.md](reader-first-technical-style.md#responses-to-reviewers).

Before drafting the response, convert unstructured comments into a private revision roadmap. For every comment, record the severity, the scientific or editorial diagnosis, the required action, needed evidence, manuscript location, response wording, owner, and verification condition. This prevents a long response letter from becoming a collection of polite but cosmetic acknowledgments.

Use this structure:

```text
Comment X: [reviewer/editor comment]

Response: [direct answer and rationale]

Specific revision: [before/after text or a complete description of the analysis, figure, table, or structural change]

Location of changes: [section, paragraph, equation, table, figure, or reference]
```

For major changes, quote or closely reproduce the revised text. Avoid entries such as "Changes made" without enough detail to verify the response. If a methodological concern requires new analysis, data, validation, or uncertainty treatment, do that work when feasible; do not close it through wording alone.

Close a roadmap item only when the revised manuscript, response, and stated evidence agree. If the available evidence cannot resolve the concern, state the boundary directly, explain why, and avoid presenting the limitation as a completed scientific answer.

When the requested evidence is available locally or through authorized sources, address a substantive reviewer concern through the needed analysis, data extraction, model evaluation, figure revision, or source verification. Do not substitute a passive limitation statement or weaker framing merely because the substantive response takes more time. If the author has not specified the preferred effort level and the alternatives differ materially in time or scope, present i) a prose-only response with its unresolved limitation and ii) a substantive response with the required work. Recommend the substantive response and proceed with it when the user has requested a thorough revision. Pause only when the work meets an explicit human-pause condition, requires unavailable evidence, or requires an author-positioning decision.

Prefer a formal narrative response with editor/reviewer headings. A tracking matrix may support the work but should not replace the submitted response. Start from [response-to-reviewers.md](../assets/templates/response-to-reviewers.md) and use [reviewer-response-matrix.csv](../assets/templates/reviewer-response-matrix.csv) internally when useful.

- Make the response readable without the manuscript open. Reproduce each figure the responses argue from, with the manuscript's own caption, under the first comment that uses it, and point later comments back to that comment rather than repeating the image.
- Take the reproduced figures and captions from the manuscript file itself, not from the figure-generation package. A figure map written before a reorder keeps the old numbering, and a figure the author redrew by hand may not exist in the package at all.
- Quote the manuscript verbatim and re-source every quote after each revision round. A quote that no longer matches is worse than no quote, since the reviewer will look for it.
- Write the supplement for readers rather than for reviewers. Material that documents the submitted version, recoverability from an archive, or what changed between rounds belongs in the response, not in a document that will be published alongside the paper.
- Carry caveats the reviewers asked for into the manuscript itself. A response that describes a limitation the manuscript no longer states will be checked and found wanting.

## Author Direct-Edit Rounds

When the author returns a version edited by hand, such as an Overleaf export or a tracked Word file, the returned version is the new base.

1. Diff it word by word against the last delivered version. Record each changed span as a before/after pair in the project notes, with the pattern it shows. The author's own edits are the strongest evidence of the author's style.
2. Treat every author change as final. Do not restore deleted text in silence. When a deletion removes reproduction detail or leaves a term undefined, flag it, and restore it only as a marked proposal. Fix only typos and grammar inside the author's new text, and log each fix. Before every later delivery, compare the draft with the author's last version as well as with the last delivered one, and undo any edit that changed the author's own wording or unit notation without a request.
3. Do not read unchanged text as approval. An author who stops partway leaves earlier drafting in place. Apply the rules the author states with the edits to the whole manuscript, including the passages the author did not touch.
4. Run the pass as a script of exact replacements. Each replacement asserts a single match and carries a reason code, such as the author's rule it applies, grammar, or consistency. Generate the change log from the script, with every number that leaves a passage listed under its entry.
5. Verify the whole document. No number is added, every removed number is accounted for, citation keys are unchanged, every removed cross-reference is intended, and every new label is referenced. Measure sentence length before and after, since reference fixes tend to merge sentences.
6. Resolve figure and section numbers from the compiled PDF before writing them in a log or a message. Figure file names keep the numbering of an earlier draft; inserting one figure shifted every later number by one.
7. Deliver the format-specific set and change log in [Highlighted Manuscript](#highlighted-manuscript).

## Correction-Driven Revisions

A late correction, such as a new calibration, a corrected denominator, or a recomputed quantity, needs a revision of its own:

1. Start from the author's latest version, not from the last version delivered.
2. Change only the sentences the correction touches. List them first from the quantities that depend on the corrected one, and re-derive each statement of group membership, threshold, ranking, extremum, or interval type, not only the numbers inside it.
3. Give every other suggested edit to the author separately, as paste-ready text. Style edits bundled with a correction hide it in the diff, reopen text the author has approved, and multiply review time just before submission.
4. After the edit, check every value in the manuscript against the regenerated outputs.

When the author edits the source in Overleaf and asks for the changes in chat rather than in a new package, give find-and-replace pairs: each `Find` string copied from the author's latest source and checked to occur exactly once, each `Replace` string ready to paste. A rebuilt package would overwrite edits made since the last export.

## Highlighted Manuscript

**Default for both polishing and revising.** Whenever an editable LaTeX or Word manuscript changes, deliver all three versions together without asking. This includes a single paragraph, a targeted correction, a figure discussion and a reviewer round. In interactive revising mode, finish the interview for the selected unit before editing. Apply only the settled edits to a copy of the supplied manuscript. Use one baseline and one set of changes for all outputs.

| Version | LaTeX | Word |
| --- | --- | --- |
| Clean | `name-clean.pdf` with final text | `name-clean.docx` with accepted edits and no revision markup |
| Red | `name-red.pdf` with additions and replacement text in red | `name-red.docx` with the same red text as ordinary font color and no pending revisions |
| Tracked | `name-tracked.pdf` with red additions and gray struck deletions | `name-tracked.docx` with native Word Track Changes that the author can accept or reject |

- Preserve the original and earlier rounds. Use a new output folder or versioned names. State the comparison baseline. Include a change log with a reason for each edit. Supply the marked LaTeX source for editing. For Word the tracked DOCX is the editable marked source.
- The red version reads exactly like the clean version. Omit deleted words entirely. A deletion-only edit may leave no red text. Keep deletions visible in the tracked version.
- Honor explicit delivery instructions, including fewer files, chat-only replacements or a different format. For an audit alone, unchanged material or pasted prose without an editable manuscript, report findings or return the requested text. Do not manufacture three duplicate files. If a required file cannot be created or verified, deliver the usable outputs and identify precisely what remains unresolved.

### Word revision checks

1. Work on copies. Identify existing revisions and comments before editing. Preserve the author's review history in the original. Use the agreed baseline for this round. If existing decisions are ambiguous, preserve them and identify the decision needed before accepting or rejecting earlier work.
2. Record each edit with tracking active or use native Word comparison or equivalent valid WordprocessingML. For text replacements retain both the deleted and inserted content. Merely turning tracking on after editing, applying red font or drawing strikethroughs does not create native changes. Word controls the display colors of native markup.
3. Derive the clean and red copies from the same final text. Disable tracking in these two files. Remove editorial comments from delivery copies once resolved and report unresolved questions separately. Preserve styles, equations, citation fields, hyperlinks, figures, tables, captions, notes and cross-references. Follow [Document Mechanics](#document-mechanics).
4. Reopen the saved files. Verify that accepting this round's changes on a disposable copy reproduces the clean version and rejecting them on a separate copy restores the baseline. Compare the red and clean text, check changed spans against the edits and confirm both are free of pending revisions. Inspect native revisions in the affected document parts, including table cells and notes where edited. For non-text changes compare the actual objects as well.
5. Render and inspect all versions at final size. Inspect the tracked copy with markup visible. Check for clipping, misplaced objects and lost fields. Report the application or method used and any checks that could not run. Do not claim Word verification based only on an XML scan.

### LaTeX revision checks

Build all three PDFs from the same revised source and baseline. Follow [Clean and Marked PDF Comparison](#clean-and-marked-pdf-comparison). Use the tracked PDF for author review and the red PDF in a reviewer response when appropriate.

- **Changes since the last round.** When the author reviews round after round, the tracked PDF against the author's base grows with every round and hides what is new. Also send a changes-only PDF built with the same tool against the last delivered version, so the author reads only the current round's edits. Keep the source of each delivered round, for example by extracting it from the delivered package before rebuilding the package.

### Marking scope for both formats

- Highlight only changed phrases, clauses, or sentences. Do not highlight unchanged portions of a paragraph, title, table, or caption.
- Use a consistent color for the editor and each reviewer when requested.
- State the color key in the response document. Avoid adding body text that changes marked-manuscript pagination unless the journal requires it.
- Keep the clean and marked sources identical except for intentional change-marking commands.
- Remove reviewer-response residue from manuscript prose.

## Citation And Structure Audit

After moving, adding, or deleting text:

1. Recheck citation keys and first-appearance order.
2. Verify high-risk citation intent semantically, especially figure permissions, datasets, software, preprints, and data availability.
3. Recheck section, figure, table, and equation numbering and cross-references.
4. Confirm that each main figure/table is cited and interpreted.
5. Confirm that figure roles, captions, and placement still support the revised narrative.
6. Check citation order in the compiled PDF, not in the source. A float can print a caption citation before the text that cites earlier sources. Extract the bracketed numbers in reading order, and confirm that each number cited for the first time is one more than the largest cited before it. Confirm also that compressed ranges print their en dash. With `elsarticle`, which loads T1 encoding, a TeX installation without `cm-super` falls back to bitmap fonts. Those can drop the dash, so `[9–13]` prints as `[9 13]` and reads as a jump in numbering. Loading `lmodern` fixes it.
7. Cite every numbered equation at least once, after it appears.
8. Define each abbreviation at its first use in the text. A nomenclature entry does not count as a definition. Drop an abbreviation the text never uses again, and drop any nomenclature symbol the text never uses.
9. Check every bibliography entry against its DOI record (title, authors, year, volume, pages), and read the rendered list. Look for initials broken by accents (`Jo\~{a}o` renders as "J. a."), lowercased names and acronyms that need braces (`{PIV}`, `{R-CNN}`, `{LabVIEW}`), missing diacritics, `et al.` or `others` in an author list, and a URL printed twice next to a DOI.


Use [citation-integrity.md](citation-integrity.md) and [scientific-figure-and-artifact-qa.md](scientific-figure-and-artifact-qa.md) for the full checks.

## Clean And Marked PDF Comparison

Compare both content and rendering:

- same page count, title, authors, abstract, keywords, acknowledgments, availability statement, and references;
- same figures, tables, captions, numbering, and permissions;
- no punctuation or spacing introduced by color macros;
- no unintentional reflow, float movement, table break, or blank page;
- no color-key paragraph, response note, or reviewer language present in only one manuscript.

For a red version made with latexdiff, redefine `\DIFadd` as red text and `\DIFdel` as empty in the generated preamble. Its extracted text must then match the clean PDF word for word. A control word swallows the space after it, so `\DIFaddend` followed by a space and a word prints the two words joined; replace it with `\DIFaddend{}` before compiling, and let the word-for-word comparison catch any remainder.

Before the word-for-word comparison, strip line numbers and rejoin words hyphenated at a line end, since red text can move line breaks. Only word differences count.

When the comparison fails only on page breaks and float positions, look for markup that changes vertical layout:

- A paragraph that opens with marked text runs `\color` in vertical mode. The resulting whatsit makes a legal page break after a section heading, and the red version can strand the heading at the foot of a page that the clean version filled. Insert `\leavevmode` before a paragraph that opens with `\DIFaddbegin` or `\DIFdelbegin` and contains added text.
- A line break inside `\DIFadd{...}` just before a display equation leaves the color reset on a line of its own. Close the group on the text line and comment out the line break.
- Find the first page whose text differs, then swap the marked version of one section at a time into the clean source until the page break moves.

Use text extraction for content and raster/page inspection for layout. Treat differences as findings to investigate; PDF extraction and raster comparison can each produce false positives.


## Document Mechanics

Revision packages in Word accumulate failures that no proofreading pass catches.

- Word re-encodes embedded images on save, typically to a quarter of their size. Disable image compression in the file before circulating a package whose figures were placed at publication resolution.
- Script edits to a `.docx` must be run-aware. Assigning to a run's text replaces every child of that run, which deletes an inline drawing whose run text is empty, and a reference manager's citation is a content control that plain-text rewriting removes without warning.
- Iterate the document body, not the paragraph list, when moving blocks. Tables are not paragraphs and are left behind.
- Guard every automated edit with a before-and-after census of numeric tokens, and declare the intended change. Anchor numeric matches on both sides: an unanchored `36.79` matches inside `36.798`, and `7.21` matches inside `37.21`.
- Make verification fail on an empty result. A checker that iterates found items reports success on a file whose items have all been destroyed.
- A constants or fixture file mirroring the manuscript drifts in one direction: an updater that rewrites matched entries never notices a deleted paragraph, so retired text keeps satisfying checks. Delete the entry when the passage goes.

## Submission Packet

Inspect every file, not only the final PDF.

Read the venue's guide for authors when the target journal is chosen, not in the last round, and record its limits and required statements. After every revision round, count the abstract words and each highlight's characters against those limits and record the counts in the change log; rounds that add bounds or definitions push the abstract over the limit without anyone noticing. Check also the statements the guide requires, such as the funding statement with the sponsor's role in the work, the data-availability statement, the declaration of competing interests, and the declaration of AI use, and how many corresponding authors the submission system accepts. Settle the corresponding-author designation with every co-corresponding author before submission, and make the title-page source match it.

The data-availability statement must cite the record version that matches the paper. Compare the public data record with the paper field by field before submission: working fluid or material, title, operating conditions as measured, calibration and scale, the train and test description, the timing method, file counts, and code location. Where the paper is right, publish a new version of the record rather than changing the paper. A procedure shortened out of the paper, such as an edge-finding method behind a calibration, belongs in the record's README. See [data-provenance-and-release.md](data-provenance-and-release.md).

Run the final check as two independent read-only passes, one on the science and one on the package, so neither anchors on the other. The science pass reads the compiled PDF for internal consistency: one value per quantity and condition across the abstract, highlights, body, captions, and conclusions; case names and figure legends that match the reported conditions; ratios recomputed from the values they summarize; abbreviations and symbols defined at first use and present in the nomenclature; and every claim within its evidence class. The package pass covers hygiene: placeholders, leftover comments, hidden text, metadata, build warnings, bibliography form, and a standalone compile.

Search for hidden text in every layer a reader or a tool can see: LaTeX comments and `\iffalse` blocks, white or near-white text, `\phantom` and tiny fonts, zero-width and Unicode tag characters in the source, text extracted from every figure PDF that is not a visible label, PDF metadata fields of the figures and of the compiled paper, and text chunks in PNG files. Report what is found and where; do not delete an author's comment without asking.

Check for:

- temporary files, lock files, obsolete drafts, comparison artifacts, and duplicate source entry points;
- placeholders, unresolved citations, prompt fragments, AI instructions, revision notes, and tracked changes/comments;
- missing figures, bibliography files, style/class files, supplements, declarations, and response documents;
- source/PDF mismatch, stale timestamps, inconsistent dates, and clean/marked divergence;
- typos, broken glyphs, reference punctuation, and permissions;
- after the author pastes replacement text: duplicated or near-duplicated paragraphs, a sentence cut off mid-clause where the old version survived beside the new one, and symbols whose decoration (hat, bar, subscript) differs between the new text and the equations;
- a reference left behind by a cut, such as `the same boundaries` after the paragraph that defined the boundaries was shortened;
- journal-specific file types, declarations, naming, and upload limits.

## Overleaf And Source Package

- Keep one documented active compile entry point unless clean and marked variants are intentionally provided.
- Remove stale alternate files such as generated autocite drafts unless they are current and documented.
- Include every referenced figure, bibliography, class/style file, and supplement required to compile.
- Use the engine required by the source. Use XeLaTeX or LuaLaTeX when `fontspec`, CJK, Devanagari, Arabic, or other Unicode font handling requires it.
- Keep the production README short and accurate. Generate it from the package (word counts, highlight lengths, file sizes) instead of carrying it forward from an earlier round, and keep revision history out of it.
- Name figure files by their printed figure numbers before upload. Files named in an earlier numbering are an invitation to a production mix-up once a figure is inserted.
- Supply the highlights as a plain-text file as well, for upload systems that take a separate highlights file.
- Compile the package after extraction in a clean temporary directory, with the same engine and bibliography tool the journal's system uses, and confirm the page count and the absence of undefined references. Confirm that the zip holds no file that the README does not list, and regenerate any sizes the README states from the files themselves.
- If a journal rejects zip uploads, prepare individual source and figure files with compatible relative paths.

Run `scripts/audit_latex_project.py` for a non-destructive mechanical preflight. Compile and visually inspect the resulting PDF before calling the package ready.
