# CALIBRATION — Minimum burden that could work, and whether it destroys the value proposition

**Labels:** FACT · INFERENCE · ASSUMPTION · UNKNOWN. Numbers from `analysis/identifiability.py` (Cramér-Rao bounds by regime) and `analysis/calibration_transfer.py` (empirical two-observable calibration under field drift).

---

## 1. Why calibration is the whole product

PHYSICS.md shows that dry density is identifiable from electrical measurements *only conditional on knowing* the soil's pore-water conductivity, clay/CEC content, solid permittivity and structure, plus bulk temperature and electrode geometry. "Calibration" is the act of pinning those. The five strategies in the brief are therefore not alternatives of convenience; they are different amounts of information supplied to an under-determined inverse problem. The table below is the central result.

| Strategy | What it pins | Best-achievable 1σ on ρ_d (pcf), Cramér-Rao, 4E, 20-pt sweep (`results/identifiability_sweep.csv`) | Empirical two-observable calibration under drift (`results/calibration_transfer.csv`) | Field burden per project | Historical precedent |
|---|---|---|---|---|---|
| **A. Universal** (factory model, no soil inputs) | nothing | 15–18 pcf (= no information beyond the ±19 pcf prior) | n/a — no constants to fit | none | Uncorrected SDG vs NDG R² = 0.17 on 16 soils (ERDC); Nebraska EDG mean |Δ| 9.9 pcf (FACT) |
| **B. Soil-family** (USCS class + gradation + Atterberg → stored model) | clay ±0.05, ε_s ±0.4, structure; not σ_w | 10–11 (CH), 12–14 (CL), 16–18 (SM), 17–18 (SP) | not simulated separately; bracketed by A and C | lab index tests already required for Proctor; 13 inputs (SDG) | SDG with soil-property correction R² 0.83 but "banding" — reads all points on a soil as one density (ERDC, FACT) |
| **C. Project-specific** (Proctor-mold electrical calibration on the borrow; EDGe-style or Purdue 3–4 mold points) | clay ±0.02, ε_s ±0.15, α ±0.02; σ_w ±25 % (lab water ≠ field water); k ±3 % | 5.7–6.5 (CH), 7–8 (CL), 13–14.5 (SM), 17–18 (SP) — physics inversion; **1.5–2.0 pcf** by empirical fit *if* field = lab conditions | pore EC ×0.7: 1.5–4.9; ×1.5: 2.8–8.2; ×2: 3.9–15.9; T +10 °C uncorrected: 5–20; clay ±0.03: 5–6 (CL), 26–33 (SM) | ≥ 24 h lab (Purdue); one Proctor set with electrodes in the mold (EDGe); redo on every material change | Purdue ±3 % ρ_d in beta tests; Delaware field-calibrated RMSE 2–3 pcf and mold-calibrated 3.6–3.9 pcf; MDI 7–25 pcf biases when mold ≠ field material (FACT) |
| **D. One-point field verification** (C plus one companion NDG/sand-cone/oven test → offset) | removes the *mean* bias of that day/location | as C for scatter; bias reset to the companion test's own error (NDG ≈ 0.3–0.5 pcf repeatability; drive cylinder 2–2.9 pcf field SD per D2937; sand cone has no ASTM precision statement) | removes the constant part of the pore-EC/T/clay drift rows above; leaves their variation | one companion test per material per day (SDG manual: 3–5; D7830: ≥ 3 sets) | ERDC: SDG R² 0.83 → 0.87 with one field point; "still has difficulty distinguishing small changes in density" (FACT) |
| **E. Multiple physical references** (C plus ≥ 3–9 companion tests spanning moisture and density; per-project regression) | absorbs soil constants *and* their field values | approaches ORACLE **only for the sampled conditions**; extrapolation reverts to C | interpolation error ≈ companion-method error (NDG-class); off-condition error as C | 6 spots × (drive pins + NDG + oven) = a half day per soil (Humboldt EDG manual); Nebraska recommended ≥ 9 (FACT) | EDG "with NDG soil model showed good agreement with NDG" but a "complex field correlation procedure" (Idaho RP 210); calibration "time consuming" (NCHRP 456 survey) (FACT) |

INFERENCE. The rows are monotone: every step down the table buys accuracy by adding reference measurements made with the very instruments the product is supposed to replace. Strategy E is the only one that reaches acceptance-grade accuracy, and it does so by making the electrical gauge an *interpolator between nuclear-gauge readings*.

## 2. Minimum calibration burden that could realistically produce acceptable results

Define "acceptable" from VALIDATION_PLAN.md: total error SD ≤ 1.5 pcf and |bias| ≤ 0.5 pcf so that false-pass of deficient lifts stays ≲ 15 % without a guard band (or ≤ 2 % with a guard band that fails < 50 % of good lifts).

INFERENCE from the tables:
1. **Strategy C alone cannot meet it** under any realistic field drift: pore-water EC changes of ±30 % (rain, water truck source) alone produce 3–8 pcf.
2. **Strategy C + in-situ bulk temperature + strategy D (one daily companion test per material)** would reduce the constant part of the drift. The remaining *within-day, within-material* variation of pore EC and fines is UNKNOWN in magnitude for real earthwork; our model says ±0.03 fines → 5–6 pcf (CL), which no daily offset removes. This is the critical unknown for this strategy (EXPERIMENT_V0.md item 5).
3. **Strategy E (≥ 6 companion tests per soil, refreshed when conditions change)** is the only strategy known to work, and it is exactly what Humboldt's EDG required and what DOTs rejected as "time-consuming" (NCHRP 456).

**Minimum burden that could work: C + inserted-thermistor temperature + D daily, with a spectral "same-soil" check that refuses to report when the soil fingerprint drifts from the calibration.** Estimated accuracy if the within-material drift is small: 2–3 pcf total (INFERENCE, model-based, unverified). That is still 2× worse than the acceptance requirement and identical to the EDG/SDG-class results DOTs have already declined.

## 3. Does the calibration burden destroy the commercial value proposition?

FACT. The value proposition of a non-nuclear gauge is speed and no licence. The nuclear gauge does a test in 1–4 minutes with a daily standard count and annual calibration, no soil-specific calibration for density (only a moisture verification on new materials; D6938 FACT).

INFERENCE.
- Strategy C adds a lab step to every new material, coupled to the Proctor test the lab already runs (EDGe's real innovation). Cost ≈ 1–2 technician-hours per material; acceptable to many labs.
- Strategy D/E requires the *nuclear gauge or sand cone to be on site anyway*. If the customer must own and license a nuclear gauge to calibrate the electrical gauge, the electrical gauge's only remaining benefit is that it can be carried by an unlicensed technician *after* the licensed one has calibrated it — a niche (contractor QC crews; military contingency, where ERDC recommended exactly this).
- The $999 price point does not change this calculus; the burden is in technician time and in the reference instrument, not in the gauge.
- The market has already priced this in: a $2–4k Chinese EDG clone exists (R2), $10.8k Humboldt EDGe exists, and adoption is minimal (NCHRP 456: no DOT recommended any). Price was never the barrier; calibration burden and lack of acceptance were.

**Conclusion:** for the product as specified (absolute ρ_d for acceptance), the calibration burden required by the physics *does* destroy the value proposition: the only accurate strategy makes the product dependent on the instrument it replaces. For the pivots (relative compaction meter; moisture-only; electrical moisture + mechanical density), calibration burden is small or nil — see SENSOR_ARCHITECTURES.md A6/A7 and EXECUTIVE_VERDICT.md.

## 4. Calibration design details, if a build proceeds anyway

INFERENCE (best practice from the Purdue/EDGe precedents plus our findings):
1. **Mold calibration in the Proctor test**: electrodes in a non-conductive mold base and lid; at each Proctor point record σ_b(f) and ε′(f) and temperature; fit the two-observable model (a, b, c, d) and store the full spectrum as a fingerprint. Cost: zero additional soil, ≈ 20 min technician time. Precedent: EDGe lab unit (AASHTO T 399), Purdue '537 mold cell (expired).
2. **Pore-water EC bridge**: measure EC of the water used in the mold and (with a cheap conductivity pen) of the water truck/borrow moisture on site; scale c, d by the ratio (Purdue f, g approach). Note this is the leg FDOT found "does not generally correspond to the field condition."
3. **Temperature**: bulk thermistor; correct σ at 2 %/°C; do *not* correct ε′ with a universal coefficient for clays (model overshoot, PHYSICS §2.4).
4. **Geometry**: rigid template with depth stops; standardize daily on open/short/load and an RC emulator; refuse if k drifts > 0.5 %.
5. **Same-soil gate**: compare the field spectral shape (normalized) with the mold fingerprint; if the Mahalanobis distance exceeds a threshold set from the mold repeatability, display "soil differs from calibration — companion test required" rather than a number. This is the honest use of the sweep and the strongest FMEA control available (FMEA.md).
6. **Companion-test logging**: every offset applied must be traceable to a companion test ID, per D7830 §8 and D3740 record-keeping.

## 5. Unknowns

- Real within-project variability of pore-water EC and fines content in compacted lifts (no literature found).
- Whether the same-soil spectral gate can detect a 0.02 fines change with < 5 % false alarms.
- EDGe (AASHTO T 399 mold calibration) independent field accuracy — no evaluation found (R2).
