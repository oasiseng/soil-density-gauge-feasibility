# Open questions — the experiment nobody has run, and what would change the verdict

Both studies stopped at the same door: a cheap, controlled, pre-registered mold experiment. This file merges the two protocols (`studies/fable/docs/EXPERIMENT_V0.md`, `studies/sol/docs/EXPERIMENT_V0.md`) into one that answers every open question at once, and lists the non-experimental unknowns that a continuation should close.

## 1. The merged V0 experiment

**Purpose.** Determine, on real compacted soil with known mass/volume/water truth, whether (a) any inexpensive non-destructive channel or combination tracks dry density within a known soil to ≤ 2 pcf after project calibration and survives realistic perturbations; (b) the perturbations that the models say are degenerate with density really are; (c) the two pivots (relative mode, moisture-only) work. It is a kill experiment: it produces no product.

**Hardware (~$500–650, lab equipment borrowed).**
- Four-terminal EIS: AD5940 evaluation board, rigid pin jig with two spacings and depth stops, open/short/RC references (~$200).
- RF permittivity: NanoVNA-H4 with a coaxial 4- or 5-spike head; S11 at 50–900 MHz, TDR transform (~$100). *Fable only; Sol's protocol stops at 200 kHz. Include it — the dielectric leg is invisible below ~30 MHz in most fills.*
- Heat pulse: dual-needle heater/temperature fixture, measured spacing and pulse energy (~$40). *Sol only; this is the channel that decides B vs D.*
- Impact: guided low-energy drop mass or solenoid, force sensor, high-g accelerometer, ≥ 25 kS/s simultaneous ADC (~$140). *Sol only.*
- Thermistors at three depths (~$25); pore-water EC pen (~$25); logger.

**Soils.** Clean sand (SP), silty sand or granular base (SM/GM), lean clay (CL); fat clay (CH) in Phase 2. Blends at ±3 % fines for the fines-drift test. Index tests and D698 Proctor for each (5–6 Proctors).

**Design.**
- Calibration set per soil: 5 Proctor-mold points, w_opt −4 … +4 %, all channels read in the mold (electrodes through a non-conductive base).
- Core matrix (Sol): 3 soils × 3 densities (90/95/100 % MDD) × 3 waters (OMC −3/0/+3) × 3 independently prepared specimens = **81 specimens**. Multiple readings on one specimen are not independent specimens.
- Perturbations at the OMC/95 % state (Fable): rebuild with mixing water at ×0.5 and ×2 EC (same ρ_d and w within ±1 pcf / ±0.5 pt, verified); measure at ≈ 10 °C and ≈ 30 °C after 24 h equilibration with thermistors at 50/100/150 mm; rebuild with ±3 % fines. These are the degenerate pairs from both models made physical.
- Relative mode (Fable Q6): one box compacted in 6 increments with pins left in place; readings after each increment; drive cylinder at increments 2, 4, 6.
- Instrument (Fable Q7): 20 full re-mounts at one state per soil; 2E vs 4E contact comparison.
- Ground truth for every specimen: mold volume or drive cylinder, wet mass before/after, D2216 water, temperature, pore-water EC, preparation history; nuclear gauge in direct transmission where the bed allows.

**Analysis.** Per channel and combination: project-specific fit on the calibration set → predict the core matrix → bias, RMSE, SD, Bland-Altman, 95 % PI (Fable `acceptance_stats.validation_stats`); leave-one-soil-out and pooled fits as the universal-calibration attack (Sol `identifiability.py`); perturbation shifts with CIs; spectral same-soil gate ROC; relative-mode monotonicity and residual; full-remount variation vs density response (Sol's interim gate); re-fit both forward models' ASSUMPTION parameters to the measured data.

**Pre-registered gates (both studies, merged).**

| Question | KILL if | STRONG SUPPORT if |
|---|---|---|
| Baseline, same soil/water/T: EM two-observable inversion | RMSE > 3 pcf on any soil or \|bias\| > 1.5 | RMSE ≤ 1.5 and \|bias\| ≤ 0.5 on all soils |
| Interim gate (Sol), any channel: density response at fixed soil/water vs full-remount variation | response < remount variation → **stop that channel** | response ≥ 3× remount variation |
| Pore EC ×2: inferred ρ_d shift | ≥ 3 pcf undetected by gate | ≤ 1 pcf |
| Temperature 10 °C, corrected with inserted thermistor | residual > 2 pcf on SP or CL | ≤ 1 pcf on all incl. CH |
| Fines ±3 %: shift | ≥ 3 pcf undetected | ≤ 1 pcf |
| Spectral same-soil gate | AUC < 0.8 at ≤ 5 % false alarm | AUC ≥ 0.95 |
| Thermal channel (Sol H2) adding to EM, project-specific | no improvement over EM-only RMSE | EM + thermal ≤ 2 pcf where EM-only > 3 |
| Impact channel (Sol H3) | no improvement, or improvement not robust to water | EM + impact ≤ 2 pcf, stable across waters |
| Universal attack (Sol H4): leave-one-soil-out | LOSO RMSE > 2× project-specific | LOSO within 1.5× |
| Relative mode (Fable Q6) | non-monotone or residual > 2 pcf-eq. | monotone, ≤ 1 pcf-eq. |
| Geometry repeatability (Fable Q7) | k > 1.5 % | ≤ 0.5 % |

**Decision rule.** Absolute density (the brief's product) is KILLED if the baseline fails, or if two of {pore EC, temperature, fines} fail with the gate failing, *and* neither thermal nor impact passes its gate. It is STRONGLY SUPPORTED only if baseline passes at the strong level and the perturbations are ≤ 1 pcf or reliably gated. Anything between is "matches the incumbents." Independently: relative-mode pass → pivot P1 is live; moisture RMSE ≤ 1 point → the moisture leg of pivots P2/P3 is live; thermal pass → Sol's hybrid deserves a Phase 2.

**Cost and time.** ≈ $500–650 hardware, ≈ $300 soils/consumables, 3–4 person-weeks in a soils lab. Sol's Phase 1 (81 specimens) and Fable's perturbation/relative/instrument sets (≈ 20 extra states) run in the same campaign.

## 2. Non-experimental unknowns worth closing

Patents (counsel):
- Maintenance-fee status and file wrapper of **US 11,041,796** (EDG LLC); reasons for allowance over US 6,963,205 / 7,219,024 / 7,040,145.
- Verbatim claim 11 of **US 8,984,946** (Troxler, EM + temperature) and all independents of **US 9,880,146**; confirm 2026-08-30 expiration of the rest of the Troxler 2005 family and of **US 8,011,248**.
- Disposition of *InstroTek v. TransTech* (E.D.N.C. 5:21-cv-265).
- Claim charts for **US 9,273,951 / 10,125,464** (optical hole volume), **US 12,241,885** (GPR), Zorn/Kessler LWD families, Acclima post-2010 TDR timing, and any thermal-density claims (CPC search not done by either study).
- Construction of "reference signal" in **US 12,411,101** cl. 11 versus direct-sampling digital I/Q.

Standards:
- Purchase **ASTM D7830/D7830M-25** and clause-map: apparatus clause (does it admit penetrating electrodes?), procedure steps, report list, any companion-verification tolerance, what changed from -14(2021)e1. Also D6780-26 (Sol notes a 2026 edition), D8153-22, D7698-21, AASHTO T 399-22.

Literature not obtained by either study:
- IEEE TGRS 2018 "broadband dielectric model for simultaneous determination of water saturation and porosity."
- Jung, Drnevich & Abou Najm 2013 temperature-correction coefficients; Yu & Drnevich 2004 c, d spreads.
- Jacobsen & Schjønning 1993 coefficients; Peplinski 1995 coefficient verification.
- Any dataset on within-project variability of pore-water EC and fines in compacted lifts (this number decides the calibration-transfer question and nobody has published it).
- Independent evaluation of the Humboldt EDGe (AASHTO T 399 mold calibration) — none found by either study.

Market:
- Actual unit volumes of SDG/EDG/EDGe/EGauge; list prices; agreement-state licence fee schedules; any DOT that formally evaluated and rejected EDGe.

## 3. What would change the verdicts

- **B → D (Sol's experiment fails):** thermal and impact channels fail their interim gates. Both studies then agree on D and on the three pivots.
- **D → B/C (Fable overturned):** a mold-calibrated, thermistor-corrected, rigid 4-pin gauge (with or without heat pulse) holds ≤ 1.5 pcf across ×0.5–×2 pore EC, ±10 °C and ±3 % fines without companion tests, or the spectral gate refuses those cases at AUC ≥ 0.95. Fable's model predicts this will not happen; it is a $750 question.
- **Either → A:** nothing short of a field campaign (≥ 3 projects × ≥ 30 pairs vs NDG direct transmission, per soil; `studies/fable/docs/VALIDATION_PLAN.md` §4) plus an owner willing to write an acceptance specification around the device's measured precision table. No agency has done so in the 13 years D7830 has existed.

## 4. How to report results

Put raw and reduced data under `data/` following `data/README.md`. Open an issue using the "Experiment result" template with the gate table filled in. Negative results are wanted.
