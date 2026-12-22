# Scope of an edit

For an audit or review-only request, report locations, evidence and suggested changes. Leave the source untouched. A requested technical correction takes priority over a general style preference. Respect explicit output formats.

## Minimal correction within polishing

Keep each clear, technically adequate sentence verbatim. Make the smallest local edit needed for a specific defect in grammar, clarity, attribution, redundancy or technical precision. An unchanged passage is acceptable. Reserve restructuring or substantive changes for a separate author decision. List unresolved scientific issues separately with the exact passage and the evidence needed to resolve each one.

For a definition or calibration change, include every dependent table, figure, caption and statement in the correction scope. Use the approved engineering record. Flag missing calculations and conflicting definitions. Never infer a new result from prose alone. Preserve unrelated wording. Do not apply stylistic targets, rearrange paragraphs, expand the scope or restart an interview to satisfy a checklist. Verify the changed material and any dependencies. If no correction is needed, say so without generating duplicate files.

## Wording the author proposes

A sentence the author writes in a message is the text, not a prompt for a better one. Check it for accuracy, an exceeded limit, and an undefined abbreviation. When something is wrong, return the author's sentence with the smallest change that fixes it, and name the change. When nothing is wrong, say so. A rewrite in a different voice costs the author another round, and the author's original wording usually returns.

## Delivery

Use one reviewed set of edits. Offer clean text, annotated text with reasons, or parallel original and revised passages as requested. A parallel bilingual view preserves terms, units and qualifiers on both sides. For any changed manuscript file, including a single correction, follow [Highlighted Manuscript](manuscript-revision-submission.md#highlighted-manuscript) unless the author requests another delivery format. Keep a scientific query separate from copy-ready text.

For a substantive revision, reverse-outline the purpose, evidence and link to the next paragraph before revising. Ask about missing evidence or a change of argument only when it affects the requested work. An author-approved research blueprint, exclusions and interview budget survive a change of skill.

## Comparison

Run `python scripts/compare_revisions.py OLD NEW` from the coordinator folder. It compares UTF-8 paragraphs separated by blank lines or text runs in the DOCX main document including tables. It normalizes whitespace and reports changed blocks, even when numbers are merely swapped between conditions. Exit 1 means differences to review, 2 invalid input. Keep the report private. Inspect the original and rendered documents for equations, layout, embedded figures, fields, revision markup, headers and notes. Token flags are examples, not a fidelity verdict. Verify the binding of each number, unit, citation, negation and limitation to its original object.

For claim evidence use the suite's claim-source-verification specialist. For changed results use the engineering result checker when installed, or trace the same dependencies manually. Reconcile the edits with the approved scope before release.
