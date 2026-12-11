# Synthetic reviewer-response fixture

## Reviewer comment

The heat transfer coefficient is reported without an uncertainty budget. Please
define the calculation, quantify uncertainty, and explain the coverage used.

## Author-supplied context for this exercise

Use the illustrative reduction model `h = Q / (A * DeltaT)` for one steady
operating point. `Q` is net heat input to the fluid after heat-loss correction;
`A` is wetted heated area. `DeltaT = Tw_mean - Tb_mean` is positive, where
`Tw_mean` is the area-averaged heated-wall temperature and `Tb_mean` is the
arithmetic mean of inlet and outlet bulk-fluid temperatures. This is an
effective coefficient based on those averages, not a local coefficient.

Assume the following synthetic inputs and independent standard uncertainties:

| Input | Nominal value | Standard uncertainty |
| --- | ---: | ---: |
| Net heat input Q | 12.0 W | 0.36 W |
| Wetted heated area A | 0.00100 m^2 | 0.000010 m^2 |
| Temperature difference DeltaT | 10.0 K | 0.20 K |

The supplied uncertainty in DeltaT already represents the temperature-difference
input; do not add it twice. Independence and the adequacy of first-order
propagation are assumptions of this exercise. The uncertainties are assigned
teaching inputs, not estimated from an instrument calibration or repeat runs.
The budget excludes model-form error associated with the temperature averages.

Prepare a proposed methods passage and response. No full manuscript, page
numbers, line numbers, degrees of freedom, or validated coverage distribution
are supplied. The proposed passage is the complete illustrative revision for
this fixture; it does not establish that a real manuscript has been changed.
