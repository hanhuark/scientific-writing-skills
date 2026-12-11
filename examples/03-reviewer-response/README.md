# 3. Address an uncertainty criticism with analysis

**Purpose:** connect a reviewer response to an explicit calculation and a matching
methods revision. All inputs and the reviewer comment are synthetic.

- [Comment, author context, and uncertainty inputs](input.md)
- [Copyable prompt](prompt.md)
- [Illustrative analysis, revision, and response](output.md)

This example is independent of the figure fixture. Its uncertainty inputs are
provided only for this exercise; they must not be retroactively attributed to
the other examples.

## Review criteria

- Define the heat-transfer coefficient, inputs, units, and averaging conventions.
- Propagate the supplied independent standard uncertainties with the stated
  first-order model, obtaining about 44.9 W m^-2 K^-1 (3.74%).
- Distinguish combined standard uncertainty from expanded uncertainty at `k = 2`.
- Do not automatically label the expanded interval a 95% confidence interval.
- Tie the response to a concrete methods passage, without inventing page/line numbers.
- Flag omitted covariance and model-form error; do not claim the synthetic
  uncertainty budget validates an experimental facility.
