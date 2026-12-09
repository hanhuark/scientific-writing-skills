# Technical Research Writing Skills

**A reader-first skill suite for technical manuscripts, conference papers,
research proposals, literature reviews, progress reports, and AI-assisted
revision.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Codex Plugin](https://img.shields.io/badge/Codex-Plugin-blue?style=for-the-badge)](.codex-plugin/plugin.json)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Plugin-purple?style=for-the-badge)](.claude-plugin/plugin.json)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Follow-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/han-hu-6a0b1630/)

Technical writing succeeds when a reader can understand the problem, evidence,
mechanism, conclusion, and boundary of the conclusion without decoding
formulaic prose.

## Skills

| Skill | Primary use |
| --- | --- |
| [technical-research-writing](skills/technical-research-writing/SKILL.md) | Coordinator for manuscript, proposal, report, and revision requests |
| [research-writing-literature](skills/research-writing-literature/SKILL.md) | Literature synthesis, citations, manuscript sections, and figure discussion |
| [research-proposal-development](skills/research-proposal-development/SKILL.md) | NSF, DOE, NASA, foundation, and internal-proposal narratives |
| [reviewer-author-loop](skills/reviewer-author-loop/SKILL.md) | Review, revise, verify, and re-review cycle |
| [research-mentor-review](skills/research-mentor-review/SKILL.md) | Constructive student-facing feedback and next actions |

## Two Modes

Every task runs in one of two modes. If your request does not name one, the
skill asks before doing anything.

| Mode | Command | What it does |
| --- | --- | --- |
| **Polishing** | `/trw-polish` | Non-interactive. Applies every stored preference, fixes typos, inconsistencies, placeholders, and hidden text, measures the prose against the active targets, and returns a finished document or section. |
| **Revising** | `/trw-revise` | Interactive. Interviews you on one section or one figure, starting with the central message in one sentence, and does not move past that unit until it is settled. |

> Polish the manuscript at path/to/paper.docx.

> Revise Section 3 of path/to/paper.docx with me.

Words such as improve, fix up, revise, tighten, and go over do not name a mode,
and the skill will not guess from them. It asks in one line. Two requests skip
the question: a purely mechanical fix runs in polishing mode, and a section
that does not exist yet runs in revising mode.

### Author style loads itself

When the `HAN_HU_STYLE_CORPUS` environment variable is set, the author style
is active in both modes without a command. When it is not set, the reader-first
defaults apply alone. The skill says in one line which style is active.

The reader-first technical style is the default for every document. Its common
defaults cover US English, SI unit spacing, evidence-matched claim verbs,
statistical wording, proposal conventions, reviewer-response practice, LaTeX and
BibTeX output, and asking before editing the user's files. An optional private
author corpus can calibrate phrasing and rhythm; it never replaces the core
writing standard and is never copied into this repository.

## Commands

`/trw-polish` and `/trw-revise` are the two entry points. Every other command is
a shortcut that presets a mode and a document type, and skips the mode question.

| Command | Mode | Use |
| --- | --- | --- |
| `/trw-polish` | polishing | Apply stored preferences to a document or section and return a finished version |
| `/trw-revise` | revising | Interview the author on one section or figure until it is settled |
| `/me-improve-manuscript` | asks | Audit and revise an existing document; asks which mode first |
| `/me-author-guided-writing` | revising | Interview the author, then draft one unit at a time |
| `/me-write-section` | revising | Draft or revise one manuscript, proposal, report, or thesis section |
| `/me-figure-discussion` | revising | Turn a figure or table into a results discussion |
| `/me-lit-review` | revising | Critical literature review |
| `/me-lit-matrix` | polishing | Literature matrix |
| `/me-proposal`, `/me-proposal-aims` | revising | Proposal narrative and aims |
| `/trw-progress-report` | polishing | Technical progress report |
| `/trw-han-hu-draft` | revising | Han Hu manuscript mode, new draft |
| `/trw-han-hu-revise` | polishing | Han Hu manuscript mode, existing manuscript |
| `/reviewer-author-loop` | its own | Review, revise, verify, and re-review |

Plugin commands can also be called with the plugin prefix, for example
`/technical-research-writing:me-write-section`.

## Scripts

| Script | Use |
| --- | --- |
| `scripts/audit_technical_writing.py` | Prose metrics: sentence length, construction rates, AI-like patterns |
| `scripts/scan_document_hygiene.py` | Placeholders, hidden and white text, tracked changes, comments, stale metadata, and text that reads as an instruction to a downstream model |
| `scripts/audit_style_calibration.py` | Compare a draft with a private author corpus |
| `scripts/audit_latex_project.py` | LaTeX project consistency |

## Scope

- Journal and conference manuscripts
- NSF, DOE, NASA, foundation, and internal proposals
- Technical progress reports and project reports
- Review articles, literature reviews, and responses to reviewers
- Abstracts, introductions, methods, results, conclusions, captions, and
  code/data availability statements

## Installation

For Codex, install from:

https://github.com/hanhuark/technical-research-writing-skills

For Claude Code:

    git clone https://github.com/hanhuark/technical-research-writing-skills.git
    claude --plugin-dir ./technical-research-writing-skills

## Relationship To Engineering Skills

[Mechanical Engineering Research Skills](https://github.com/hanhuark/mechanical-engineering-research-skill)
provides domain judgment for thermal-fluid systems, CFD, experiments,
correlations, uncertainty, and engineering data analysis. Use this repository
as the general writing workflow, then add the engineering suite when technical
validity depends on domain-specific knowledge.

The two plugins are designed to be installed together. This repository owns the
writing skills (`research-writing-literature`, `research-proposal-development`,
`reviewer-author-loop`, `research-mentor-review`) and the writing commands; the
engineering suite keeps the domain, data-analysis, slide, and schematic skills.
The two share no skill or command names. For a persistent Claude Code install
without `--plugin-dir`, clone each repository into the user skills folder,
where Claude Code loads a folder that contains `.claude-plugin/plugin.json` as
a plugin:

    git clone https://github.com/hanhuark/technical-research-writing-skills.git ~/.claude/skills/technical-research-writing-skills
    git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git ~/.claude/skills/mechanical-engineering-research

Update each with `git pull --ff-only` and restart Claude Code.

## Contributing

Do not add unpublished manuscripts, proposals, reviewer reports, student
records, sponsor-restricted material, or identifiable derivatives. Contributions
should improve reusable writing or verification workflows.
