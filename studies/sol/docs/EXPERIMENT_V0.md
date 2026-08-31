# V0 decisive experiment

## Question

Does compacted-soil density produce a stable, separable signal after water, material, temperature, salinity, contact, and support effects are varied—and does either thermal heat capacity or controlled impact add enough independent information to make a project-calibrated decision materially better than EM alone?

V0 is a kill experiment. It does not produce a density gauge, enclosure, mobile app, ASTM result, or commercial model.

## Hypotheses

- **H1 EM-only:** Within one known soil, a full 100 Hz–200 kHz four-terminal spectrum tracks controlled dry-density changes after water/temperature correction.
- **H2 thermal:** Heat capacity plus independent volumetric water supplies a density-sensitive equation that survives probe remounting.
- **H3 impact:** Force/acceleration response supplies independent performance information and improves density classification only after water/material calibration.
- **H4 universal attack:** A model trained on some soils will fail or widen uncertainty on an unseen soil.

## Hardware

1. AD5940 evaluation system with current-limited four-terminal pin jig, two pin spacings, and open/short/R-C references.
2. Removable dual-needle heater/temperature fixture with measured spacing and pulse energy.
3. Guided low-energy impact mass or solenoid, force sensor, 25–64 kS/s simultaneous acquisition, and suitable accelerometer.
4. Temperature sensors, insertion depth/force record, plate tilt/seating record, raw-data logger.
5. Existing laboratory balance, calibrated Proctor molds, compaction equipment, drying oven, D2216 containers, thermometer, and water-EC meter.

Hardware target: approximately $470 using the lean BOM in `BOM.md`; laboratory equipment and labor excluded.

## Materials and state matrix

### Sequential minimum

Phase 1 uses three soils chosen to maximize contrast:

- clean low-fines sand;
- silty sand or granular base with moderate fines;
- low-plasticity clay.

For each soil:

- density targets: 90%, 95%, 100% of its measured MDD;
- water targets: OMC −3 percentage points, OMC, OMC +3 points, adjusted if physically impossible or near saturation;
- three independently prepared specimens per cell.

Total Phase 1: `3 soils × 3 densities × 3 waters × 3 replicates = 81 specimens`.

If any channel shows pre-registered support, Phase 2 adds high-plasticity clay and prespecified pore-water-EC/temperature/contact adversaries. Full core matrix becomes 108 specimens before adversarial repeats.

Do not treat multiple readings on one specimen as independent specimens.

## Ground truth

For every specimen:

- soil/source ID and characterization;
- controlled mold volume;
- wet mass before/after testing;
- D2216 gravimetric water on representative material;
- calculated wet/dry density and RC from the correct Proctor;
- specific gravity where phase calculations are evaluated;
- temperature and pore-water EC;
- preparation/compaction history.

The known mold state is the primary V0 truth. Nuclear and sand cone are unnecessary in Phase 1 and would add cost without resolving the basic identifiability question.

## Acquisition sequence

1. Assign blind random specimen ID; operator cannot see density/water target.
2. Weigh and record temperature.
3. Run electronics references.
4. Acquire EM spectra at two spacings with five full removals/reinsertions or repositionings.
5. Insert thermal fixture twice at prespecified separate locations; record pre-drift, pulse energy, and full recovery curve.
6. Remove fragile probes.
7. Seat impact plate under a controlled rule; acquire three impacts and monitor trend. Impact is last because it can alter the specimen.
8. Reweigh, sample water, and archive metadata/photos.

Randomize the order of specimens. Balance device/operator blocks. If channel order itself is being studied, use separate replicates rather than casually changing it.

## Adversarial specimens

Prespecify before model fitting:

- same \(\theta=w\rho_d/\rho_w\), different \(w\) and \(\rho_d\);
- same target density, 10× pore-water EC;
- fixed state with dry versus deliberately damp surface;
- fixed state with one poor-contact pin;
- controlled shallow rock and void away from/under sensor;
- fixed lift specimen over soft and stiff support blocks for impact;
- 10 °C and 35 °C blocks if chamber/storage is practical.

These cases test whether out-of-domain and failure detection works, not just mean prediction.

## Features and analysis

Retain raw signals. Prespecified derived features:

- real/imaginary transfer impedance, magnitude, phase, and repeat dispersion by frequency;
- spectral slopes/relaxation summaries and reciprocity/contact diagnostics;
- thermal peak, time-to-peak, integrated energy, fitted heat capacity/conductivity, fit residual;
- impact peak force, impulse, contact time, acceleration, rebound, damping, and spectral response;
- temperature, EC, spacing, insertion depth/force, plate tilt, support, and operator/device.

Analyses:

1. plot density response at fixed soil/water and water response at fixed soil/density;
2. estimate partial slopes and signal-to-reposition-noise ratios;
3. find physically different nearest neighbors in normalized sensor space;
4. compare EM, EM+thermal, EM+impact, and all-channel models using specimen-grouped cross-validation;
5. hold out an entire water level and then an entire soil;
6. report MAE, RMSE, bias, repeatability, prediction intervals, Bland–Altman differences, and 94/96% decision separation;
7. rerun including every adversarial case; no post-hoc deletion.

Use the executable scaffold in `analysis/`; replace synthetic rows with the locked V0 schema rather than rewriting decision metrics after data collection.

## Pre-registered gates

### Bench channel gate

- R-C magnitude repeatability ≤0.25% and phase ≤0.3° after reconnect/remount.
- Impact input-energy coefficient of variation ≤1% on reference anvil.
- Thermal reference-block fitted heat-capacity coefficient of variation ≤2% after full remount.

Failing channels are repaired before soil testing.

### EM-only density gate

**Continue project-specific research only if all are met:**

- within-soil grouped dry-density RMSE ≤2.5 pcf averaged across soils;
- absolute bias ≤1.0 pcf per soil;
- density perturbation at fixed water has signal-to-reposition-noise ratio ≥3 in at least two of three Phase-1 soils;
- adversarial same-volumetric-water states are separated or correctly marked inconclusive;
- no individual soil exceeds 4.0 pcf RMSE.

**Universal calibration is killed** if leave-one-soil-out RMSE exceeds 3 pcf or its empirical interval cannot meet the false-pass rule. The current evidence makes this the expected result.

### Thermal channel gate

Continue only if fitted heat capacity is monotonic with density at fixed water in all Phase-1 soils, full-remount CV ≤3%, and project-specific heat-capacity/water density RMSE ≤2.5 pcf. Otherwise thermal remains a research signal, not a product channel.

### Impact channel gate

Continue as a performance channel if input-normalized response repeatability CV ≤5% and it separates controlled density/support/moisture states reproducibly. It passes as a density feature only if it improves blind project-specific density RMSE by at least 20% without worsening held-out-soil or false-pass behavior.

### Fusion gate

Strong support for V1 requires:

- project-specific grouped dry-density RMSE ≤2.0 pcf;
- mean bias within ±1.0 pcf;
- full-reposition SD ≤1.0 pcf;
- empirical prediction intervals that correctly make uncertain 94–96% cases inconclusive;
- at least 70% of non-adversarial cases classified without violating the false-pass policy;
- material/EC/contact adversaries detected or conservatively referred.

Phase 1 does not have enough independent failing cases to prove a 5% field false-pass rate. It can only reject obviously inadequate architectures and estimate the sample size for `VALIDATION_PLAN.md`.

## Stop rules

Stop product work immediately if:

- EM density response is smaller than remount/contact variation in two or more soils;
- fusion accuracy comes mainly from soil label, target compaction energy, or leaked ground-truth metadata;
- thermal density error remains at the published several-pcf scale;
- impact response is dominated by support block/lift geometry without reliable detection;
- one-point recalibration reverses or materially changes PASS/FAIL ordering;
- high-error adversarial cases look in-domain and receive confident outputs.

## Schedule and deliverable

- Week 1: fixtures and non-soil channel verification.
- Week 2: first 27 specimens (one soil) and interim signal/noise gate.
- Weeks 3–4: remaining Phase-1 specimens only if the first gate survives.
- Phase 2 only after locked Phase-1 analysis.

Deliverable: raw-data archive, preparation log, immutable analysis manifest, channel-by-channel kill decision, and a written recommendation. Do not build a commercial enclosure during V0.

