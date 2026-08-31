# VALIDATION PLAN — Statistical acceptance methodology and the accuracy actually required

**Labels:** FACT · INFERENCE · ASSUMPTION · UNKNOWN. Code: `analysis/acceptance_stats.py` (decision-error simulation, metric functions `validation_stats`, `gauge_rr`, `sample_size`). Results: `results/acceptance_curves.csv`, `results/sample_size.csv`, `figures/fig4_acceptance_rates.png`.

---

## 1. Why R² is not the metric

FACT. Every DOT evaluation that reported R² alone made the device look better than it was: the SDG reached R² 0.83–0.87 after correction while being "unable to distinguish as much change in dry density as did the nuclear gauge" (ERDC); Vermont's EDG had R² 0.91 with a 2.5 pcf mean offset; Delaware's mold calibration had R² 0.96–0.97 yet 3.6–3.9 pcf RMSE (2–3 pcf with field calibration). R² measures how much of the *range* of the reference is explained, and the range in a field data set (95–125 pcf) is dominated by soil-to-soil differences that the gauge was told about through its soil model. What matters for a pass/fail decision is the error at a given true value.

## 2. Required metrics (paired gauge vs reference, per soil and pooled)

Implemented in `validation_stats()`:

- **Bias** (mean difference) with 95 % CI; **MAE**; **RMSE**; **SD of differences**.
- **Bland-Altman**: limits of agreement bias ± 1.96·SD; regression of difference on mean to test proportional bias (p-value reported); plot required.
- **95 % prediction interval** for a *new single* gauge reading: t₀.₉₇₅,n−1·SD·√(1+1/n). This is the number a specifier cares about.
- **Repeatability** (same operator, same spot, re-seat, ≥ 20 readings per D7830 §12 — FACT) and **reproducibility** (≥ 3 operators × ≥ 6 locations), via ANOVA gauge R&R (`gauge_rr()`).
- **False-pass and false-fail rates** at the specification limit, computed from the decision model below, *not* from the fraction of data points that happened to agree.
- **Reference uncertainty budget**: NDG repeatability 0.26–0.46 pcf direct transmission (D6938, FACT); sand cone: no precision statement, drive cylinder 2–2.9 pcf field SD (D2937, FACT); Proctor maximum d2s 1.2–3.9 pcf single-lab to multi-lab (D698/D1557, FACT). Any accuracy claim below the reference's own uncertainty is unverifiable.

Report R² too, but never alone.

## 3. Decision model at the 95 % Proctor specification

ASSUMPTION (documented in the code): true relative compaction of tested lifts follows a mixture 0.8·N(97.0, 1.5²) + 0.2·N(93.5, 1.5²) — most lifts built to or above spec, one in five deficient. Gauge reading = truth + bias + N(0, s²). 1 pcf = 0.83 % RC at a 120 pcf Proctor maximum. PASS if reading ≥ 95 % (+ optional guard band).

Results (`results/acceptance_curves.csv`, zero bias, no guard band):

| Gauge total error SD (pcf) | False PASS: P(pass | deficient) | False PASS of materially bad lifts (< 93 %) | False FAIL: P(fail | adequate) | Overall wrong decisions |
|---|---|---|---|---|
| 0.3 (NDG repeatability) | 4.7 % | 0.0 % | 1.7 % | 2.4 % |
| 0.5 | 7.4 % | 0.0 % | 3.0 % | 4.0 % |
| 1.0 | 13.3 % | 0.2 % | 6.7 % | 8.3 % |
| 1.5 | 18.3 % | 1.6 % | 10.7 % | 12.5 % |
| 2.0 | 22.7 % | 4.9 % | 14.8 % | 16.7 % |
| **3.0 (calibrated EDG/SDG class)** | **28.8 %** | **12.2 %** | 21.7 % | 23.4 % |
| 4.0 | 33.1 % | 18.8 % | 27.0 % | 28.5 % |
| 6.0 (uncorrected SDG/EDG class) | 38.3 % | 28.1 % | 33.5 % | 34.7 % |

With a guard band of 1.645·s (accept only if reading ≥ 95 % + 1.645·s, which holds the false-pass of an exactly-borderline lift near 5 %):

| s (pcf) | Guard band (pcf) | False PASS (deficient) | False FAIL (adequate) |
|---|---|---|---|
| 0.5 | 0.8 | 0.4 % | 13.6 % |
| 1.0 | 1.6 | 0.7 % | 31.5 % |
| 1.5 | 2.5 | 1.0 % | 48.0 % |
| 2.0 | 3.3 | 1.4 % | 60.5 % |
| 3.0 | 4.9 | 1.9 % | **75.1 %** |

With a +1 pcf uncorrected bias (gauge reads high) and no guard band, false-pass of deficient lifts is 34 % even at s = 0.3 pcf and 34–40 % for s ≤ 3 pcf — bias is more dangerous than scatter.

INFERENCE — the accuracy requirement. Because a false PASS is the serious error, the product must either (i) have s ≲ 1 pcf and |bias| ≲ 0.3 pcf, giving ~13 % false-pass of marginal lifts and essentially zero false-pass of materially bad lifts, or (ii) run with a guard band, in which case s must be ≲ 1 pcf for the false-fail rate to stay under about a third. **At the 3 pcf class that calibrated electrical gauges actually achieve in the field, the gauge passes 29 % of deficient lifts and 12 % of materially bad ones, or — if guard-banded to be safe — fails three quarters of good lifts.** Either way it is not a useful acceptance instrument. This is the quantitative form of the DOT consensus in NCHRP 456.

Note on the reference: including the Proctor's own multilab uncertainty (SD 1 pcf) raises a 1 pcf gauge's false-pass from 13.3 % to 17.6 % relative to *physical* truth (`results/acceptance_proctor.csv`) — but this error is common to nuclear testing as well and does not discriminate between gauges.

## 4. Validation protocol (if a build proceeds)

1. **Bench repeatability**: 20 re-seatings per spot, 6 spots, 3 operators, 3 soils → gauge R&R; acceptance: repeatability SD ≤ 0.5 pcf, GRR ≤ 0.8 pcf (ASSUMPTION: 1/3 of the 1.5 pcf total budget).
2. **Test-bed accuracy** (controlled box or test pad, 3 soils × 3 moistures × 3 compaction levels, ≥ 3 replicates = ≥ 81 points, ground truth by drive cylinder/sand cone + oven, NDG in parallel): report bias, RMSE, Bland-Altman per soil; acceptance: |bias| ≤ 0.5 pcf, SD ≤ 1.5 pcf per soil, no proportional bias (BA slope p > 0.05).
3. **Drift tests**: same bed re-measured after pore-water EC change (×0.5, ×2 by irrigation), after +10 °C/−10 °C diurnal cycle, after 3 % fines blend; acceptance: shift ≤ 1 pcf each, or the same-soil gate must refuse.
4. **Field**: ≥ 3 projects, ≥ 30 paired tests each vs NDG (direct transmission) and ≥ 10 vs sand cone/drive cylinder, using the intended calibration workflow only; acceptance: pooled SD ≤ 1.5 pcf, per-project |bias| ≤ 1 pcf, false-pass/false-fail computed from paired decisions ≤ the s = 1.5 row above.
5. **Sample size**: to demonstrate RMSE ≤ 2 pcf against the alternative RMSE ≥ 3 pcf (α 0.05, power 0.9) requires **n = 29 paired tests** with observed RMSE < 2.33; RMSE ≤ 1 vs ≥ 2 requires n = 12 with observed < 1.29 (`results/sample_size.csv`). Per soil. The reference method's own error inflates observed RMSE, so a device at 1 pcf tested against sand cones (2–3 pcf) can never demonstrate it — use NDG direct transmission or drive cylinders on fine soils as the reference for precision claims, and sand cone/oven as bias anchors.

## 5. What "success" would look like — and what it would not

INFERENCE. A defensible claim is "s ≤ 1.5 pcf and |bias| ≤ 0.5 pcf per soil under the specified calibration workflow, demonstrated on ≥ 3 soils × ≥ 29 pairs each with a 95 % prediction interval of ± 3 pcf." A correlation plot with R² = 0.9 across many soils is not success; neither is a prototype that produces plausible numbers on one sand.
