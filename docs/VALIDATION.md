# Packaging, migration, and example checks

## 0.5.2 editorial and verification checks

Checked on Windows on 2026-12-11.

- Fifteen public tests passed, including synthetic editorial candidates,
  abstract/conclusion closings, legacy Windows encoding, shared CLI behavior,
  and the existing discovery adapters. The new tests reproduced the missing
  diagnostics and encoding failure before their implementation was corrected.
- The repository command and installed skill run one canonical editorial
  helper. JSON and text output remain advisory and use UTF-8.
- The plugin and marketplace validators passed. Both plugin versions agree
  at 0.5.2. The existing optional missing-icon warning remains.
- All five canonical skill packages passed frontmatter/naming validation.
  Relative links and generated discovery adapters were checked.
- Private passage-level writing evaluations informed the changes. Manuscript
  text, human labels, generated revisions, and detailed scores remain outside
  this repository. The final review-and-correction stage was exercised on
  candidate outputs; no broad compliance or cross-harness quality claim follows.
- Source preservation, final contextual review, and exceptions were recorded
  privately. These were prose checks, not independent validation of experiments,
  external references, figures, or document layout.
- The local Codex writing installation was backed up and synchronized. All
  60 canonical files matched the updated source afterward.

## 0.5.1 preference-routing checks

Checked on Windows on 2026-12-11.

- All five canonical skills passed `quick_validate.py`. Relative Markdown
  links resolved.
- The six adapter regression tests passed and generated adapters were current.
- Both plugin manifests agree at 0.5.1. Claude's plugin and marketplace
  validators passed. The existing optional missing-icon warning remains.
- The existing README demonstration still matches its reference answer. The
  editorial helper ran on its extracted prose and reported zero colons,
  semicolons, and forms of `establish`.
- The README and writing-workflow guide were rendered locally and visually
  inspected. Neither had horizontal overflow.
- Self-review checked author selection with and without a private corpus,
  direct specialist routes, mode precedence, the final-check requirement,
  and confidentiality. This was an instruction review, not a model benchmark.
- A local Codex installation was updated after checking for local edits and
  saving a backup. All 60 canonical package files matched the source afterward.
  Codex's own discovery returned all five writing skills enabled without errors.
- No independent model runs on manuscript revisions were performed. These
  checks do not demonstrate first-pass writing compliance. The
  [workflow map](WRITING_WORKFLOW.md) separates required reads from run evidence.

## 0.5.0 harness and demonstration checks

Checks performed on Windows on 2026-12-11.

- Six adapter tests passed, including link resolution, drift detection,
  obsolete-entry reporting, and rejection of invalid skill names.
- All five generated workspace adapters match the canonical names and
  descriptions. Their links point to the maintained skill packages.
- A clean Skills CLI installation selected the complete canonical packages.
  All 59 installed files matched their sources, with Git line endings normalized.
- The README's revised paragraph matches the example reference answer. It
  preserves the five numerical values and contains no colon, semicolon,
  broad "establish" verb, or unnecessary contrast construction.
- The new demonstration is independently constructed. A local comparison
  found no shared sequence of twelve words with the private drafts inspected
  for writing patterns. No private source files or excerpts are included.
- Relative links were checked and the README and integration guide were
  rendered locally and visually inspected.
- The MorphMind profile has no local file dependencies. Its upload route
  remains subject to account availability and has not been tested in MorphMind.
- Native Antigravity, Cursor, and MorphMind model runs and writing-quality
  benchmarks were not performed. The profile and adapters are prepared assets.

## 0.4.0 migration record

Checks performed on Windows on 2026-12-11 for package version 0.4.0.
These checks establish naming, packaging, migration, and fixture consistency.
They do not establish writing effectiveness, scientific validation, or official
public-directory approval.

## Package and skill validation

- Claude Code 2.1.341: the plugin and marketplace manifests passed
  `claude plugin validate`.
- The coordinator and four specialist skills passed the skill-creator
  `quick_validate.py` checks for frontmatter and naming.
- Both plugin manifests and the marketplace entry identify `scientific-writing`.
  Plugin versions agree at 0.4.0; the marketplace remains `ned3-scientific-writing`.
- All fifteen command files have current names. The installed Claude inventory
  contains twenty distinct invocations: five skills and fifteen commands,
  with no command/skill basename collision.
- Active documentation and references contain no former coordinator identifier
  or legacy command prefixes. The migration guide deliberately documents the
  former interface; the changelog retains historical version notes.
- The Claude validator retains an optional missing-icon warning for public
  directory presentation. No public-directory submission or approval is claimed.

## Isolated installation and migration

- The new marketplace plugin installed successfully into a separate
  `CLAUDE_CONFIG_DIR`; its details showed version 0.4.0 and the current inventory.
- After the migration was pushed, a fresh GitHub marketplace installation also
  reported version 0.4.0 enabled. A separate temporary GitHub installation of
  0.3.0 was migrated using the guide's uninstall, marketplace-update, and install
  sequence; the final listing contained the new plugin and no former plugin.
- Skills CLI 1.10.1 copied all five skills into an isolated Codex project.
  Installed files were compared with their package sources, including renamed
  cross-skill references and coordinator metadata.
- A separate skills-only project was upgraded from the previous five-skill set
  by removing the former coordinator and installing the new five-skill set.
  The final discovery list contained only the current skills.
- In that Windows test, agent-filtered Skills CLI removal reported success but
  left the shared coordinator discoverable. Unfiltered removal removed it;
  the migration guide uses that sequence and requires a final discovery check.
- Tests used temporary installations, not the user's normal host configuration.

## Scientific fixture and helper preservation

- Sixty-five existing instruction, reference, and skill-metadata files were
  compared with the pre-migration commit. Only the intended identifier, command,
  coordinator-title, and coordinator-description substitutions differed.
- Twenty-three scientific fixture, template, and helper files match their
  pre-migration content after normalizing Git text line endings. No example
  values, reference answers, helper logic, or templates changed.
- Paragraph increase: `(1800 - 1200) / 1200 = 50%`.
- Figure endpoint increase: `(2100 - 1200) / 1200 = 75%`.
- All six SVG point coordinates match the CSV values under the declared scales.
- The uncertainty example remains `h = 1200 W m^-2 K^-1`,
  `u_c(h) = 44.8998886 W m^-2 K^-1`, and `U(h) = 89.7997773 W m^-2 K^-1`
  at `k = 2`, consistent with its rounded reference answer.
- These are checks on synthetic inputs under the stated assumptions, not
  experimental uncertainty estimates or validation of a physical model.

## Documentation inspection

- Relative Markdown link targets and every documented fully qualified command
  were checked against the package files.
- README and migration guide were rendered locally and visually inspected.
- The renamed coordinator's helper entry points were smoke-tested; the
  hygiene scanner accepts file paths directly rather than `--help`.

## Not evaluated

- No model-driven end-to-end writing run or comparative benchmark was performed.
  Reference answers remain Codex-authored illustrations.
- No independent human review, Linux/macOS installation, document export,
  or journal-submission workflow was evaluated.
- Local Markdown previews are not a pixel-identical reproduction of GitHub's UI.
