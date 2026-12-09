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

## Simple Use

> Improve the manuscript at path/to/paper.docx. Make the language professional
> and clear, remove AI-style writing, and check for inconsistencies.

The coordinator audits the artifact, directly revises safe editorial issues,
and asks focused questions only when an author decision about the story,
evidence, claim, or structure is needed. It does not begin a long interview or
load every skill by default.

Use the author-guided interview for a new draft, major rewrite, or an explicit
request to be interviewed or grilled.

For Han Hu manuscripts, the suite also carries documented reader-first style
preferences, a private-corpus calibration protocol, and dedicated draft and
revision commands. The corpus remains local and is never copied into this
repository.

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

## Contributing

Do not add unpublished manuscripts, proposals, reviewer reports, student
records, sponsor-restricted material, or identifiable derivatives. Contributions
should improve reusable writing or verification workflows.
