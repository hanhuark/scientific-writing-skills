# Packaging and example checks

Checks performed on Windows on 2026-12-10 for package version 0.3.0.
These checks establish packaging and fixture consistency. They do not establish
writing effectiveness, scientific validation, or official directory approval.

## Package installation

- Claude Code 2.1.341: plugin and marketplace manifests passed
  `claude plugin validate`.
- The marketplace was added and `technical-research-writing@ned3-scientific-writing`
  installed into a separate `CLAUDE_CONFIG_DIR`, without changing the user's
  normal Claude configuration. Plugin listing reported version 0.3.0 enabled;
  inventory included five skills and fifteen command files.
- Skills CLI 1.10.1 discovered all five skills and copied them into an isolated
  project for Codex using `--agent codex --copy --yes`.
- The Claude validator reported an optional missing-icon warning for public
  directory presentation. No public-directory submission or approval is claimed.

## Scientific fixture checks

- Paragraph increase: `(1800 - 1200) / 1200 = 50%`.
- Figure endpoint increase: `(2100 - 1200) / 1200 = 75%`.
- All six SVG point coordinates match the CSV values under the declared axis scales.
- The uncertainty example gives `h = 1200 W m^-2 K^-1`,
  `u_c(h) = 44.8998886 W m^-2 K^-1`, and `U(h) = 89.7997773 W m^-2 K^-1`
  at `k = 2`, consistent with the rounded reference answer.
- The calculations use synthetic assigned inputs and stated assumptions;
  they are not experimental uncertainty estimates.

## Documentation inspection

- Relative Markdown link targets were checked across the repository.
- README and the figure-example page were rendered locally; the README and
  figure were visually inspected for readability and clipping.
- Existing helper entry points were inspected. The hygiene scanner takes file
  paths directly; it does not implement a `--help` option.

## Not evaluated

- No model-driven end-to-end runs of the installed plugin or comparative writing
  benchmark were performed. Reference answers are Codex-authored illustrations.
- No independent human review, Linux/macOS installation, document export,
  or journal-submission workflow was evaluated.
- Local Markdown previews are not a pixel-identical reproduction of GitHub's UI.
