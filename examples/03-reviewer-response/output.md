# Illustrative reference answer

**Provenance:** Codex-authored reference calculation and proposed prose.
All scientific inputs and the reviewer comment are synthetic. This is not a
captured plugin run or a revision to a real submitted manuscript.

## Calculation

For `h = Q / (A * DeltaT)`, the nominal value is

```text
h = 12.0 / (0.00100 * 10.0) = 1200 W m^-2 K^-1
```

With independent inputs and first-order propagation,

```text
u_c(h) / h = sqrt[(u(Q)/Q)^2 + (u(A)/A)^2 + (u(DeltaT)/DeltaT)^2]
           = sqrt[0.03^2 + 0.01^2 + 0.02^2]
           = 0.0374166
u_c(h) = 44.9 W m^-2 K^-1 (3.74%)
U(h) = 2 * u_c(h) = 89.8 W m^-2 K^-1 (7.48%), with coverage factor k = 2
```

Dimensional check: `W / (m^2 * K) = W m^-2 K^-1`.
The relative uncertainties are dimensionless. The coverage factor alone does
not establish 95% coverage without distributional and degrees-of-freedom information.

## Proposed methods passage

In this synthetic example, the effective heat transfer coefficient is
`h = Q / [A(Tw_mean - Tb_mean)]`, where `Q` is net heat input after heat-loss
correction, `A` is wetted heated area, `Tw_mean` is the area-averaged heated-wall
temperature, and `Tb_mean` is the arithmetic mean of inlet and outlet bulk-fluid
temperatures. Independent standard uncertainties of 0.36 W, 0.000010 m^2,
and 0.20 K are assigned to `Q = 12.0 W`, `A = 0.00100 m^2`, and
`Tw_mean - Tb_mean = 10.0 K`, respectively. First-order propagation gives
`h = 1200 W m^-2 K^-1` with combined standard uncertainty
`u_c(h) = 44.9 W m^-2 K^-1` (3.74%). Expanded uncertainty is
`U(h) = 89.8 W m^-2 K^-1` using `k = 2`. No coverage probability is assigned.
This budget excludes model-form error in the temperature-averaging approximation.

## Proposed response

The proposed methods passage above defines the coefficient and adds an explicit
uncertainty budget for the synthetic operating point. Using the supplied
independent standard uncertainties, first-order propagation yields a combined
standard uncertainty of 44.9 W m^-2 K^-1 (3.74%) and an expanded uncertainty
of 89.8 W m^-2 K^-1 at `k = 2`. The passage distinguishes these quantities
and identifies the omitted model-form error. A real submission should replace
these assigned inputs with the study's supported budget and identify the
location in the revised manuscript after insertion and pagination.

## Evidence still needed for real research

- Instrument/calibration and heat-loss evidence supporting the input uncertainties.
- Repeatability assessment and covariance, especially for shared sensors or reductions.
- A check that the averaging model and first-order approximation fit the system.
- Coverage assumptions and effective degrees of freedom if a probability is reported.
- Verification of the inserted passage, affected results, and final manuscript locations.
