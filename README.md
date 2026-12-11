# Scientific Writing Skills

**AI-assisted writing and revision for research papers, proposals, and reviewer responses.**

Developed by [Han Hu](https://github.com/hanhuark) and the
[NED³ Laboratory](https://ned3.uark.edu/) at the University of Arkansas.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-Plugin-6f42c1)](.claude-plugin/plugin.json)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-5_skills-176b9c)](skills)

Polish an existing draft or develop a section through an author interview.
The workflows emphasize clear arguments, evidence-matched claims, and preservation
of equations, numbers, units, and citations. You remain responsible for the
scientific interpretation and final text.

[Try a paragraph](#try-a-paragraph) · [Worked examples](examples/README.md) ·
[Installation and updates](docs/INSTALLATION.md) · [Migration guide](docs/MIGRATION.md) ·
[Changelog](CHANGELOG.md)

## Try a paragraph

**Claude Code:** add this repository's marketplace and install the plugin:

```text
/plugin marketplace add hanhuark/scientific-writing-skills
/plugin install scientific-writing@ned3-scientific-writing
```

Start a new session or run `/reload-plugins`, then enter:

```text
/scientific-writing:polish Polish the paragraph below. Preserve numbers, units, citations, and evidence limits. Return a revised paragraph and unresolved author decisions.
```

Paste your paragraph after the instruction. Start with public or synthetic
material while learning your host's behavior.

**Codex and other Agent Skills clients:** with Node.js/npm installed, run:

```sh
npx skills add hanhuark/scientific-writing-skills
```

Select your host, then ask: “Use scientific-writing in polishing mode
on the paragraph below.” This installs skills; Claude slash commands require
the plugin installation above. See [requirements, local development, updates,
and migration](docs/INSTALLATION.md).

## See the intended revision

The following is an **illustrative editorial example using synthetic inputs**,
not experimental evidence or a captured run of the installed plugin.

**Before**

> It is important to note that the area-averaged heat transfer coefficient
> increased from 1200 to 1800 W m^-2 K^-1 when the Reynolds number increased from
> 2000 to 4000. This is a 50% increase. This remarkable improvement proves that
> turbulent mixing is the dominant mechanism and that the higher flow rate is
> universally optimal for cooling.

**After**

> For single-phase flow through the heated channel, the area-averaged heat
> transfer coefficient increased by 50%, from 1200 to 1800 W m^-2 K^-1, as the
> Reynolds number increased from 2000 to 4000. This comparison establishes the
> coefficient increase between the two supplied operating points; identifying
> the responsible mechanism or a preferred operating condition requires
> flow-regime evidence and a pressure-drop or pumping-power comparison.

The numerical comparison is preserved. Unsupported mechanism and optimization
claims are removed, and the evidence needed for those claims is identified.
[Inspect the input, prompt, reference answer, and review criteria](examples/01-paragraph-revision/README.md).

## Three workflows to start with

| Task | Supply | Intended output |
| --- | --- | --- |
| Polish a paragraph or section | Draft, context, protected terminology, and sources where relevant | Revised text, change explanation, and unresolved author decisions |
| Discuss a figure or table | Figure/data, definitions, uncertainty, and intended takeaway | Author-guided caption and discussion with bounded interpretation |
| Address a reviewer comment | Comment, manuscript passage, and supporting analysis | Revision plan, proposed text, response, and verification needs |

These workflows also support literature synthesis, proposals, and progress reports.
A missing analysis or citation cannot be repaired by better wording alone.

## Worked examples

| Example | What it demonstrates |
| --- | --- |
| [1. Paragraph revision](examples/01-paragraph-revision/README.md) | Preserve numerical meaning and identify unsupported claims |
| [2. Figure discussion](examples/02-figure-discussion/README.md) | Connect coefficient and pressure-drop trends without inventing a mechanism or optimum |
| [3. Reviewer response](examples/03-reviewer-response/README.md) | Calculate uncertainty and draft a matching methods passage and response |

![Synthetic heat-transfer and pressure-drop example](examples/02-figure-discussion/figure.svg)

All three examples provide inputs, copyable prompts, illustrative reference
answers, and review criteria. Scientific inputs are synthetic; outputs were
authored in Codex and have not been independently evaluated as installed-plugin
runs. [Provenance and instructions for recording your own run](examples/README.md).

## Two modes

| Mode | Entry point | Behavior |
| --- | --- | --- |
| **Polishing** | `/scientific-writing:polish` | Apply writing preferences, revise safe editorial issues, and report unresolved scientific or author decisions |
| **Revising** | `/scientific-writing:revise` | Interview the author about one section or figure, settle its message and evidence boundary, then draft that unit |

When a request does not choose a mode, the coordinator asks once. Explicit
commands avoid that question. Purely mechanical fixes use polishing; first
drafts use revising. Supplied documents are preserved through a new version or
marked copy.

## Skills

| Skill | Primary use |
| --- | --- |
| [scientific-writing](skills/scientific-writing/SKILL.md) | Coordinate manuscripts, proposals, reports, and revision |
| [research-writing-literature](skills/research-writing-literature/SKILL.md) | Literature synthesis, citations, sections, and figure discussion |
| [research-proposal-development](skills/research-proposal-development/SKILL.md) | NSF, DOE, NASA, foundation, and internal proposals |
| [reviewer-author-loop](skills/reviewer-author-loop/SKILL.md) | Review, revise, verify, and re-review |
| [research-mentor-review](skills/research-mentor-review/SKILL.md) | Constructive feedback and next steps for student work |

## Command reference

The plugin and coordinator skill are both named `scientific-writing`.
Claude Code commands use that namespace, for example
`/scientific-writing:write-section`. Version 0.4.0 changes the previous plugin
identifier and command names; existing users should follow the
[migration guide](docs/MIGRATION.md). Legacy aliases are not included.

| Command | Use |
| --- | --- |
| `/scientific-writing:polish` | Polish a document or section |
| `/scientific-writing:revise` | Work through a section or figure with the author |
| `/scientific-writing:improve-manuscript` | Improve an existing document; asks for the mode |
| `/scientific-writing:author-guided-writing` | Interview the author, then draft one unit |
| `/scientific-writing:write-section` | Draft or revise one manuscript, proposal, report, or thesis section |
| `/scientific-writing:figure-discussion` | Develop a figure or table discussion |
| `/scientific-writing:literature-review`, `/scientific-writing:literature-matrix` | Literature synthesis or a literature matrix |
| `/scientific-writing:proposal`, `/scientific-writing:proposal-aims` | Proposal narrative or aims |
| `/scientific-writing:progress-report` | Technical progress report |
| `/scientific-writing:reader-review` | Professional-reader and non-specialist clarity review |
| `/scientific-writing:reviewer-loop` | Review, revise, verify, and re-review |
| `/scientific-writing:han-hu-draft`, `/scientific-writing:han-hu-revise` | Optional Han Hu manuscript shortcuts |

## Verification helpers

| Script | Purpose |
| --- | --- |
| [audit_technical_writing.py](scripts/audit_technical_writing.py) | Prose metrics and selected writing-pattern checks |
| [scan_document_hygiene.py](scripts/scan_document_hygiene.py) | Placeholders, hidden text, tracked changes, comments, and selected instruction-like content |
| [audit_style_calibration.py](scripts/audit_style_calibration.py) | Private author-corpus configuration audit |
| [audit_latex_project.py](scripts/audit_latex_project.py) | LaTeX project consistency checks |

Helpers are screening tools, not proof of scientific correctness or AI authorship.
The audit scripts accept `--help`; the hygiene scanner accepts file paths directly:

```sh
python scripts/scan_document_hygiene.py examples/01-paragraph-revision/output.md
```

Python 3.10+ is required; document production and rendering depend on the host's
tools and dependencies. See the [packaging and example checks](docs/VALIDATION.md).

## Optional author style

The default is reader-first research prose. An authorized private corpus can
support author-specific calibration using the
[generic protocol](skills/scientific-writing/references/author-style-calibration-protocol.md).
The existing `HAN_HU_STYLE_CORPUS` configuration activates Han Hu manuscript
mode when set; it is optional and is not needed for the examples or general use.
Private exemplar text must stay outside this public repository.

## Scope and limits

- Intended for journal and conference papers, literature reviews, proposals,
  progress reports, and responses to reviewers.
- Source checking requires access to actual sources. Unavailable evidence must
  remain unresolved; a citation's existence does not establish claim support.
- Numerical values, uncertainty, equations, and conclusions require author review.
  A skill cannot supply absent experiments, validation, or domain expertise.
- DOCX, PDF, and LaTeX output requires appropriate tools in the selected host;
  installing these skills alone does not install document-processing software.
- This is an MIT-licensed instruction and helper package. Model access and fees
  are separate. This repository's marketplace is not an official directory listing.

For thermal-fluid validity, CFD, experiments, and uncertainty, add
[Mechanical Engineering Research Skills](https://github.com/hanhuark/mechanical-engineering-research-skill)
as the domain layer. The writing suite and engineering suite have distinct
skill and command names.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Useful contributions include installation
fixes, reproducible examples, clearer verification workflows, and reviewed
translations. Share only material you have permission to redistribute. Do not
commit unpublished manuscripts, proposals, reviewer reports, student records,
private style corpora, or sponsor-restricted material.

If the project helps your work, a star makes it easier for others to discover.
For a problem or suggestion, open an issue with a minimal public or synthetic example.
