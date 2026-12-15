# Changelog

## Unreleased

### Added

- Revising mode opens each unit on its role, in three levels: the paper's
  central message and specific claims, the claim the unit supports and how,
  and what makes the unit necessary. An earlier analysis choice that creates
  the need is questioned before the unit is revised. A unit that supports no
  claim is cut, moved to the supplement, or sent back to that choice before
  any wording work.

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
