---
name: technical-research-writing
description: Apply reader-first, claim-preserving technical writing judgment to journal and conference manuscripts, NSF/DOE/NASA proposals, progress reports, literature reviews, reviewer responses, and AI-assisted revision.
---

# Technical Research Writing

## Default Route

For a plain request to improve a research document, first read
[manuscript-intake-and-defaults.md](references/manuscript-intake-and-defaults.md).
Apply [reader-first-technical-style.md](references/reader-first-technical-style.md),
including its common defaults for language, units, claims, proposals, reviewer
responses, and output files, to every writing task before selecting any
additional route.
Audit the artifact, directly revise safe editorial issues, and ask focused
questions only when a story, evidence, claim, or structural decision requires
author judgment.

## Specialist Skills

- [research-writing-literature](../research-writing-literature/SKILL.md)
- [research-proposal-development](../research-proposal-development/SKILL.md)
- [reviewer-author-loop](../reviewer-author-loop/SKILL.md)
- [research-mentor-review](../research-mentor-review/SKILL.md)

## Router

| Task | Read |
| --- | --- |
| New draft, major rewrite, or explicit interview | [author-guided-ai-writing.md](references/author-guided-ai-writing.md) |
| Manuscript or section | [paper-writing-style.md](references/paper-writing-style.md) |
| Literature review | [literature-review.md](references/literature-review.md) and [citation-integrity.md](references/citation-integrity.md) |
| Proposal or budget | [proposal-development.md](references/proposal-development.md) and [budget-and-justification.md](references/budget-and-justification.md) |
| Progress report | [progress-reports.md](references/progress-reports.md) |
| Submission or reviewer response | [manuscript-revision-submission.md](references/manuscript-revision-submission.md) |
| Default technical style and common defaults | [reader-first-technical-style.md](references/reader-first-technical-style.md) |
| Final clarity edit | [anti-formulaic-writing.md](references/anti-formulaic-writing.md) |
| Author-specific private-corpus calibration | [author-style-calibration-protocol.md](references/author-style-calibration-protocol.md) |
| Han Hu manuscript mode (`/trw-han-hu-draft`, `/trw-han-hu-revise`, or an explicit request) | [han-hu-research-style.md](references/han-hu-research-style.md) and [han-hu-style-calibration-protocol.md](references/han-hu-style-calibration-protocol.md), with the private corpus located by `HAN_HU_STYLE_CORPUS` |

## Han Hu Manuscript Mode

This optional mode applies an author-specific style on top of the reader-first
defaults. Use it only when the user invokes `/trw-han-hu-draft` or
`/trw-han-hu-revise` or asks for Han Hu manuscript mode. Read
[han-hu-research-style.md](references/han-hu-research-style.md), then follow
[han-hu-style-calibration-protocol.md](references/han-hu-style-calibration-protocol.md),
which reads the private corpus path from the `HAN_HU_STYLE_CORPUS` environment
variable. Check each unit draft against the Measured Prose Targets in
`han-hu-research-style.md` with `scripts/audit_technical_writing.py` and report
the numbers. Without an accessible corpus, apply the style reference and state
that exemplar retrieval was unavailable.

## Standard

Write for understanding. Each paragraph has one central purpose, normally in
its first sentence, and later sentences develop it with evidence, mechanism,
comparison, limitation, or implication. Preserve equations, numbers, units,
citations, definitions, and evidence boundaries. Do not invent sources, data,
or conclusions, and do not strengthen claims during editing.
