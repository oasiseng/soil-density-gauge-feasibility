# Validation and statistical acceptance plan

## Governing principle

The product is validated on decisions and uncertainty, not on correlation. A high \(R^2\) can coexist with unacceptable bias, wide individual errors, and false passes.

## Pre-registered performance claims

Claims must be selected before the blind field set is opened. Recommended V1 density targets for a known, calibrated project material:

| Metric | Gate | Rationale |
|---|---:|---|
| Dry-density mean bias | within ±1.0 pcf | Larger systematic error materially shifts RC |
| Dry-density RMSE | ≤2.0 pcf | Ambitious but still produces an inconclusive zone |
| Dry-density repeatability SD, full reposition | ≤1.0 pcf | Button-repeat precision is not enough |
| Moisture MAE | ≤0.8 percentage point | Needed for dry-density conversion and construction control |
| Empirical 95% prediction-interval coverage | 90–98% | Detects miscalibrated interval; width also reported |
| False PASS for true RC ≤94% | ≤5% one-sided upper confidence bound | Life/safety and payment risk; primary gate |
| False FAIL for true RC ≥96% | ≤20% | Controls commercial nuisance cost |
| Automatic result availability | ≥70% outside declared exclusions | A precise instrument that almost always says inconclusive has little value |
| Device/operator reproducibility | added SD ≤1.5 pcf | Captures real deployment variation |

These are proposed engineering gates, not ASTM limits.

## Why near-boundary precision is severe

With an unbiased Gaussian error and no guard band, limiting `P(PASS | true RC=94%)` to 5% requires combined one-sigma uncertainty no greater than about 0.61 percentage point RC, or 0.73 pcf at a 120 pcf MDD. That combined value includes instrument, sampling, reference, and Proctor uncertainty.

The executable analysis shows that a nominal 2–4 pcf instrument cannot safely make a hard 95.0% decision near the boundary. It needs a three-way rule:

- **PASS:** lower one-sided confidence bound exceeds 95%;
- **FAIL:** upper one-sided confidence bound is below 95%;
- **INCONCLUSIVE:** reference method required.

See [`acceptance_risk_summary.md`](../analysis/outputs/acceptance_risk_summary.md).

## Study stages

### Stage 0 — electronics and fixture verification

No soil models. Verify open/short/R-C loads, stable saline/dielectric phantoms, force reference, impact anvil, thermal reference block, temperature, timing, raw-data integrity, and interlocks.

Gate: every channel meets the bench targets in `ELECTRONICS.md`, and remount/reconnect variance is quantified.

### Stage 1 — controlled laboratory identifiability

- at least six materially distinct soils: clean sand, silty sand, sandy silt, low-plasticity clay, high-plasticity clay, and gravelly material within the intended method scope;
- 3 density × 3 water × 3 independent specimens = 27 states per soil, 162 specimens total;
- five full-reposition sensor readings per specimen;
- temperature blocks and pore-water-EC perturbations on a prespecified subset;
- known wet mass, mold volume, D2216 water, dry density, Proctor curve, gradation, Atterberg limits, and specific gravity where used;
- sensor operators blinded to target state.

Use grouped validation: hold out entire specimens, then entire water levels, then entire soils. Never split repeated readings from one specimen across train and test.

### Stage 2 — controlled field comparison

- at least three projects and six material sources;
- deliberately sample 90–100% RC, both sides of optimum water, and ordinary failure surfaces;
- pair device readings with D1556/D6938/D2937 as material-appropriate and reference water;
- duplicate reference methods on at least 15% of locations;
- randomize operator/device/order;
- record lift thickness, underlying layer, roller history, weather, surface condition, and time separation.

Calibration projects and blind validation projects must be separate.

### Stage 3 — reproducibility and ruggedness

- at least three devices and three operators;
- temperature, battery, wear, transport, drop, dust/water, electrode replacement, and calibration-age blocks;
- as-found checks before recalibration;
- firmware/model rollback and report reproduction.

### Stage 4 — agency pilot

Run advisory-only beside the contract method. Do not use V1 results for acceptance or payment until the agency approves the method and the validation report.

## Statistics

For dry density, water, wet density, and RC report:

- mean error and 95% CI;
- MAE, RMSE, median absolute error, and percentile errors;
- repeatability and reproducibility variance components;
- Bland–Altman difference-versus-mean plot/statistics and limits of agreement;
- Deming or other errors-in-variables slope/intercept, not ordinary regression alone;
- heteroscedasticity versus soil, water, density, temperature, EC, operator, and device;
- empirical 90/95% prediction intervals with calibration checked on untouched data;
- false-pass and false-fail matrices at 1% RC bands;
- PASS/FAIL/INCONCLUSIVE coverage;
- out-of-domain sensitivity/specificity;
- results with and without every prespecified exclusion—never silently delete outliers.

`R²` may be reported only as a secondary descriptive statistic with within-soil and leave-one-soil-out results.

## False-pass sample size

If zero false passes are observed in 59 independent truly failing cases, the exact one-sided 95% upper bound is approximately 5%. Fewer than 59 zero-event cases cannot substantiate a ≤5% false-pass claim. Cases must be independent locations/specimens, not repeated button presses.

If events occur, use an exact binomial interval and continue sampling under a pre-specified plan. Do not change the threshold after seeing the field results without a new blind validation set.

## Ground-truth uncertainty

For each paired location, retain:

- reference method and apparatus;
- operator and procedure metadata;
- wet mass, volume/counts, water result, corrections, and raw report;
- time and spatial offset from device reading;
- estimated reference uncertainty;
- reason for any disagreement or invalidation.

Use a latent/reference-consensus analysis on the duplicated-method subset. The proposed device must not be tuned to whichever reference happens to be favorable.

## Software/model controls

- immutable raw data;
- versioned feature extraction and model artifact;
- training/calibration/validation membership manifest;
- reproducible environment and fixed random seeds;
- unit tests for all equations, units, rounding, and decision logic;
- no model update without regression comparison and revalidation;
- report displays the same authoritative values used by decision logic;
- explicit `research only` or `advisory` watermark until acceptance gates pass.

## Governing decisions

1. If EM-only fails Stage 1 but fusion passes, kill the EM-only product and continue the hybrid experiment.
2. If fusion predicts stiffness well but density poorly, pivot to a performance screen; do not relabel stiffness as equivalent density.
3. If project-specific fusion exceeds 2 pcf RMSE or misses the false-pass gate, it is advisory mapping only.
4. If a direct mass-volume prototype controls combined error near 1–1.5 pcf with manageable time, prioritize that pivot.
5. If no route classifies a useful portion of field cases without extensive references, stop commercialization.

