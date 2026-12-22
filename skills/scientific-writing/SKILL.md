---
name: scientific-writing
description: Apply reader-first, claim-preserving scientific writing judgment to journal and conference manuscripts, NSF/DOE/NASA proposals, progress reports, literature reviews, reviewer responses, and AI-assisted revision. Runs in two modes, polishing and revising.
---

# Scientific Writing

## Scope before mode selection

For a review-only request, give findings without rewriting. For claim support, use [this suite’s verifier](../claim-source-verification/SKILL.md) or check the source manually if unavailable. For proofreading or a named correction, use **minimal correction** within polishing. Follow [correction scope](references/correction-scope.md) before broader preferences. An explicit full polish remains available. These scope rules also apply to direct specialist requests.

Carry forward the approved purpose, decision owner, definitions, units, sources, exclusions, output columns, author profile and remaining research interview rounds. A handoff never resets the three-round research intake or requires a second confirmation of a settled plan. Preserve unresolved evidence gaps. Use an author interview for new substantive writing decisions only.

## Two Modes

Each writing task within the chosen scope runs in one of two modes. Choose the mode before reading any other
reference, before opening the document, and before writing a single sentence.

| Mode | What it does | Ends with |
| --- | --- | --- |
| **Polishing** | Non-interactive. Correct only the requested defects in a minimal pass. Apply the full preference checklist for comprehensive polishing. Finishes the whole document or the requested section. | An updated document and a report |
| **Revising** | Interactive. Interviews the author on one section or one figure and does not move past it until that unit is settled. | A settled unit, an updated decision record, and the drafted text |

### Choosing the mode

**If the request names a mode, use it.** `/scientific-writing:polish` and `/scientific-writing:revise` name it
explicitly. So do phrases such as "polish this", "clean this up", "grill me",
"interview me", "let's work through Section 3".

**If the request does not name a mode, ask.** Ask once, in one line, before
doing anything else:

> Polishing or revising? Polishing applies your stored preferences and returns
> a finished draft. Revising opens an interview on one section or figure.

Do not guess. A plain request to "improve", "fix up", "revise", "tighten", or
"go over" a document does not name a mode: those words have been read both ways
by the same author in the same week. Asking costs one line. Guessing wrong
costs a full pass in the wrong register, which is the failure this routing
exists to prevent.

Exceptions where the mode is unambiguous and the question is skipped:

- A request confined to mechanics with no judgment in it, such as a typo, a
  unit, a cross-reference, a citation key, or a formatting rule, runs in
  polishing mode without asking.
- An explicit language-only or no-question editing request uses polishing.
- A request for something that does not exist yet, such as a new section or a
  first draft, runs in revising mode without asking, because there is nothing
  to polish.

A mode holds until the author changes it. Do not re-ask inside a session.

## Author Style

Read [writing-preferences-and-checks.md](references/writing-preferences-and-checks.md)
before proposing wording. It governs author-profile selection, the preflight,
and verification across this suite, including direct specialist invocations.

For work authored or supervised by Han Hu or an explicit request for NED3
style, read [ned3-research-style.md](references/ned3-research-style.md)
in full. The public rules apply even without a private corpus. The
`NED3_STYLE_CORPUS` variable (legacy fallback `HAN_HU_STYLE_CORPUS`)
configures optional exemplar retrieval and may
also supply a default profile when the author is otherwise unspecified.
It never overrides an identified different author or current instructions.

## Common Ground

Both modes read, in this order:

1. [manuscript-intake-and-defaults.md](references/manuscript-intake-and-defaults.md)
2. [reader-first-technical-style.md](references/reader-first-technical-style.md)
3. The author style, when active.
4. The document-type reference from the router below.
5. [reader-perspective-review.md](references/reader-perspective-review.md),
   the professional-reviewer and layman-reviewer clarity gates.
6. [anti-formulaic-writing.md](references/anti-formulaic-writing.md).
7. The selected mode reference below. These are required reads, including
   when the skill is invoked without a slash command.

## Router

Read the row that matches the document, in addition to the common ground above.

| Document | Read |
| --- | --- |
| Manuscript or section | [paper-writing-style.md](references/paper-writing-style.md) |
| Proposal or budget | [proposal-development.md](references/proposal-development.md) and [budget-and-justification.md](references/budget-and-justification.md) |
| Literature review | [literature-review.md](references/literature-review.md) and [citation-integrity.md](references/citation-integrity.md) |
| Progress report | [progress-reports.md](references/progress-reports.md) |
| Submission or reviewer response | [manuscript-revision-submission.md](references/manuscript-revision-submission.md) |
| Review article | [review-article-workflow.md](references/review-article-workflow.md) |
| Figure, dataset, or released artifact | [scientific-figure-and-artifact-qa.md](references/scientific-figure-and-artifact-qa.md) and [data-provenance-and-release.md](references/data-provenance-and-release.md) |

A proposal is a document type, not a mode. Routing to
`proposal-development.md` does not suppress the interview, and it does not
replace the author style.

## Mode References

- Polishing: [polishing-mode.md](references/polishing-mode.md)
- Revising: [revising-mode.md](references/revising-mode.md), which runs the
  interview in [author-guided-ai-writing.md](references/author-guided-ai-writing.md)
  using [author-interview-question-bank.md](references/author-interview-question-bank.md)

## Specialist Skills

- [research-writing-literature](../research-writing-literature/SKILL.md)
- [research-proposal-development](../research-proposal-development/SKILL.md)
- [reviewer-author-loop](../reviewer-author-loop/SKILL.md)
- [claim-source-verification](../claim-source-verification/SKILL.md)
- [research-mentor-review](../research-mentor-review/SKILL.md)

For explicitly requested specialist support, see [companion routing](references/companion-routing.md).

## Standard

Complete the preflight and final checks in
[writing-preferences-and-checks.md](references/writing-preferences-and-checks.md).
Report files actually read and checks actually run. A link or an installed
file does not demonstrate that its instructions were applied.

Write for understanding. Each paragraph has one central purpose, normally in
its first sentence, and later sentences develop it with evidence, mechanism,
comparison, limitation, or implication. Preserve equations, numbers, units,
citations, definitions, and evidence boundaries. Do not invent sources, data,
or conclusions, and do not strengthen claims during editing.

Never overwrite the supplied document. In both polishing and revising, deliver
**clean, red and tracked** versions of every changed manuscript by default.
For LaTeX, provide three PDFs and the marked source. For Word, provide three
editable DOCX files with native Word Track Changes in the tracked copy.
Follow [Highlighted Manuscript](references/manuscript-revision-submission.md#highlighted-manuscript)
for the change log, checks and exceptions. Honor explicit output instructions.
