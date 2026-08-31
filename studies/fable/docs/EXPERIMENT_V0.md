# EXPERIMENT V0 — The smallest physical experiment that can kill or strongly support the concept

**Labels:** FACT · INFERENCE · ASSUMPTION. Thresholds are fixed *before* data collection and derived from VALIDATION_PLAN.md (decision utility) and PHYSICS.md (degeneracy predictions). Electronics per ELECTRONICS §6 and BOM §1 (≈ $450 plus borrowed lab equipment). Duration: ≈ 3 weeks of technician time in a soils lab with a compaction test bed.

---

## 1. Purpose and the questions it must answer

The analysis says the concept fails not on electronics but on **calibration transfer**: field drift in pore-water EC, temperature and fines produces 3–16 pcf errors that a Proctor-mold calibration cannot remove, and the spectrum cannot tell those drifts apart from a density change (degeneracy pairs, PHYSICS §3.1). That is a model result built from published relationships and stated assumptions. The experiment tests the model's *predictions* directly, on real soil, with the cheapest hardware that can measure the two observables.

Questions (each with a pre-registered PASS/FAIL):
- Q1 **Baseline**: with the same soil, water and temperature as calibration, does a two-observable electrical inversion reach ≤ 2 pcf RMSE? (model: 1.5–2.0)
- Q2 **Degeneracy — pore water**: at unchanged ρ_d and w, does changing pore-water EC by ×0.5 and ×2 shift the inferred ρ_d by ≥ 3 pcf? (model: 2–16 pcf)
- Q3 **Degeneracy — temperature**: does a 10 °C change, corrected with an inserted thermistor at 2 %/°C, leave ≤ 1 pcf residual on sand/lean clay and on fat clay? (model: yes for SP/CL, no for CH)
- Q4 **Degeneracy — fines**: does a ±3 % fines blend at unchanged ρ_d and w shift inferred ρ_d by ≥ 3 pcf? (model: 5–6 CL; 25–35 SM)
- Q5 **Gate**: can a spectral same-soil statistic detect the Q2/Q4 perturbations with ≤ 5 % false alarms on unperturbed re-placements?
- Q6 **Relative mode (pivot A7)**: at a fixed pin set, is the change in the observables across compaction increments monotone and resolvable to ≤ 1 pcf-equivalent?
- Q7 **Instrument floor**: cell-constant repeatability of a rigid template on compacted soil (target < 0.5 %) and 2E vs 4E contact effects.

## 2. Equipment

- Compaction test bed: 3 rigid boxes ≈ 0.5 × 0.5 × 0.35 m (or 300 mm-diameter × 350 mm steel drums) allowing pins to be driven 200 mm with ≥ 100 mm clearance to walls (ASSUMPTION: 100 mm clearance suffices for a 100 mm Wenner spacing; verify with a wall-proximity test). Alternative: 6-inch Proctor molds for calibration points (Purdue/EDGe precedent) plus the boxes for "field" points.
- Compaction: vibratory plate or hand rammer to reach 88–100 % of Proctor maximum in controlled increments.
- Ground truth: drive cylinder (ASTM D2937, ≥ 850 cm³) ×3 per state and/or sand cone; oven water content (D2216); nuclear gauge in direct transmission at 150 mm as a third reference (available per the brief). Balance 0.1 g; oven.
- Electronics (BOM §1): AD5940 eval (4-wire, 1–200 kHz), NanoVNA-H4 with coaxial 5-spike head (100–500 MHz S11), 3 thermistors, standards, EC pen.
- Water: tap water (EC ≈ 0.03–0.08 S/m), de-ionized water, and a NaCl solution at 2× and 4× the tap EC.

## 3. Soils (3 states of nature)

1. **SP/SM** poorly graded sand with ≤ 8 % fines (the identifiability worst case; TDR best case).
2. **CL** lean clay, PI 10–20, ≤ 10 % retained No. 4 (the typical embankment fill).
3. **CH** fat clay, PI > 25 (the known problem soil for every electrical device).
Blends for Q4: soil 1 with +3 % and soil 2 with ±3 % passing-No.-200 fines from the same source. Index tests (D6913, D4318), Proctor (D698) for each soil and blend — 5 Proctors.

## 4. Design

**Calibration set (per soil):** 5 Proctor-mold points spanning w_opt − 4 to + 4 %, each with electrical readings (σ spectrum, ε′ at 100–500 MHz, T) taken through the mold with electrodes in a non-conductive base (Purdue '537 geometry, expired). Fit the two-observable constants (a, b, c, d) and record the spectral fingerprint.

**Field-analog set (per soil):** in the boxes, 3 water contents (w_opt − 3, w_opt, w_opt + 3) × 3 compaction levels (≈ 90, 95, 100 % of maximum) = 9 states, each measured with 3 electrode placements (re-driven) × 3 sweeps; ground truth by drive cylinder ×3 + oven ×3 per state.

**Perturbation sets (soil 1 and 2; soil 3 for Q3 only):** starting from the w_opt / 95 % state:
- Q2: rebuild the same state with mixing water at ×0.5 (DI-blended) and ×2 EC (target ρ_d and w within ±1 pcf / ±0.5 pt of the reference state, verified by drive cylinder) — 2 extra states per soil.
- Q3: the reference state measured at ≈ 10 °C and ≈ 30 °C (cold room / heat lamp with 24 h equilibration; thermistors at 50, 100, 150 mm depth) — 2 extra conditions per soil, all 3 soils.
- Q4: rebuild the reference state with the ±3 % fines blend — 1–2 extra states per soil.
- Q6: one box compacted in 6 increments from loose to 100 %, pins left in place, readings after each increment, drive cylinder at increments 2, 4, 6.
- Q7: 20 re-placements at one state per soil (D7830 §12 style) plus 2E/4E comparisons.

**Counts:** 3 soils × 9 states = 27 base states; + 4 (Q2) + 6 (Q3) + 3 (Q4) + 6 (Q6) ≈ 46 states; ≈ 140 electrical placements, ≈ 420 sweeps, ≈ 140 drive cylinders, ≈ 140 oven samples, 5 Proctors. Ground-truth sample size per soil (≥ 27 field-analog pairs) is close to the n = 29 needed to demonstrate RMSE ≤ 2 vs ≥ 3 pcf (`results/sample_size.csv`).

## 5. Measurements

At each placement: 4-wire |Z| and phase at 20 log-spaced frequencies 1–200 kHz (AD5940); S11 of the coaxial head 50–900 MHz (NanoVNA) reduced to apparent permittivity at 100, 200, 500 MHz and a TDR-transform K_a; pin contact impedances (2E permutations); thermistor temperatures; timestamp; photo. Standards (open/short/load, RC emulator) at start and end of each session.

## 6. Analysis (all code in `analysis/`, extended with a data loader)

- Fit a, b, c, d per soil from the mold set; invert the field-analog set; compute bias, RMSE, SD, Bland-Altman, 95 % PI, R² (`validation_stats`), per soil and pooled (Q1).
- Perturbation shifts: mean inferred ρ_d(perturbed) − ρ_d(reference) with CI from the 3 placements × 3 sweeps (Q2–Q4).
- Gate: Mahalanobis distance of normalized spectra from the mold fingerprint; ROC across perturbations vs re-placements (Q5).
- Relative mode: regress observables on drive-cylinder ρ_d across increments; residual SD in pcf-equivalent (Q6).
- Repeatability: SD of k (from the LF resistance permutation ratio) and of inferred ρ_d over 20 re-placements; 2E vs 4E contact resistance distribution (Q7).
- Cross-check the forward model: compare measured σ(θ, ρ_d, T) and ε′(θ, ρ_d) with `soil_models.py` and re-fit its ASSUMPTION parameters (α, MW gain, surface conductivity scaling) — the experiment also calibrates the simulator for any follow-on work.

## 7. PASS/FAIL thresholds (pre-registered)

| Question | KILL if | STRONG SUPPORT if | Rationale |
|---|---|---|---|
| Q1 baseline | RMSE > 3 pcf on any of the 3 soils, or |bias| > 1.5 pcf | RMSE ≤ 1.5 pcf and |bias| ≤ 0.5 pcf on all 3 | If the electrical inversion cannot do ≤ 3 pcf even under identical conditions, nothing downstream matters; ≤ 1.5 is the useful-decision level (VALIDATION §3) |
| Q2 pore EC | Uncorrected shift ≥ 3 pcf at ×2 EC on SP or CL *and* the gate (Q5) does not flag it | Shift ≤ 1 pcf at ×2 (model wrong in the product's favour) | A ≥ 3 pcf undetected shift means a rainy week or a new water truck changes pass/fail |
| Q3 temperature | Corrected residual > 2 pcf on CL or SP over 10 °C | ≤ 1 pcf on all soils incl. CH with a single correction model | Temperature is the largest controllable lever; failure on the common soils kills; failure on CH only narrows scope |
| Q4 fines | Shift ≥ 3 pcf for ±3 % fines on CL, undetected by gate | ≤ 1 pcf | Borrow variability of 3 % fines is routine |
| Q5 gate | AUC < 0.8 for detecting Q2/Q4 perturbations at ≤ 5 % false alarm | AUC ≥ 0.95 | Without a working gate, the product cannot refuse the measurements it will get wrong |
| Q6 relative mode | Non-monotone or residual > 2 pcf-equivalent across increments at fixed pins | Monotone, residual ≤ 1 pcf-equivalent | Determines whether pivot A7 is real |
| Q7 instrument | k repeatability > 1.5 % on compacted soil with the rigid template | ≤ 0.5 % | Above 1.5 % the instrument floor alone exceeds the budget |

**Overall decision rule.** The concept (absolute ρ_d for acceptance) is KILLED if Q1 fails, or if two of {Q2, Q3, Q4} fail with Q5 failing. It is STRONGLY SUPPORTED only if Q1 passes at the strong level *and* Q2–Q4 shifts are ≤ 1 pcf or reliably gated (Q5 ≥ 0.95). Anything in between is "matches the incumbents" — and the incumbents' fate is documented.

Independent of the main decision, Q6 passing (relative mode) and the moisture-only accuracy from Q1 (w RMSE ≤ 1 point) are the go/no-go inputs for the pivots in EXECUTIVE_VERDICT.md.

## 8. Cost and schedule

Electronics and probes ≈ $450 (BOM §1); soils, water, consumables ≈ $300; technician time ≈ 12–15 days (Proctors 2, bed construction and states 7, perturbations 3, analysis 2); lab equipment and nuclear gauge borrowed. **Total ≈ $750 out of pocket plus ~3 person-weeks.** If the founders insist on spending money before accepting the analytical verdict, this is the maximum they should spend before Q1–Q5 are answered.

## 9. What this experiment does not do

It does not build a product, an enclosure, BLE, or an app; it does not test field ergonomics, gravel, utilities or operators; it does not settle IP. It answers only whether the physics permits the product — which is the question that comes first.
