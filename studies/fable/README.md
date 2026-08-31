# Fable — Feasibility attack on the $999 non-nuclear electrical soil density gauge

**Task (from the brief, `../../brief/ORIGINAL_BRIEF.md`):** act as principal engineer and try to *disprove* that a sub-$1,500 electrical/electromagnetic soil density + moisture gauge, at < $500 prototype / < $300 production cost, can determine dry density and moisture accurately enough for construction compaction acceptance under an ASTM D7830-type workflow.

**Verdict: D — KILL IT, as specified.** Three pivots survive and a ≈ $750 experiment can confirm or overturn the kill. Read `docs/EXECUTIVE_VERDICT.md` first.

Date of analysis: 2026-08-31. Every claim is labelled FACT (sourced), INFERENCE (derived, assumptions stated), ASSUMPTION, or UNKNOWN. Nothing here is a legal opinion.

---

## The reasoning chain

1. **What does the spec need?** Dry density ρ_d and water content w, decided against ≥ 90–102 % of Proctor maximum (23 states at ≥ 95 %, FACT) with a false PASS being the serious error. → `docs/VALIDATION_PLAN.md` §3 quantifies this: at 3 pcf total error the gauge passes 29 % of deficient lifts or, guard-banded, fails 75 % of good ones; **≤ 1–1.5 pcf total error is required** for a useful decision. The nuclear gauge is at 0.3–0.5 pcf repeatability (FACT, D6938).

2. **What does electricity see?** Only volumetric water θ (strongly), conductivity of the pore water and clay surfaces (strongly), temperature (2 %/°C), and the solid fraction (weakly, through a solid permittivity that varies with mineralogy). → `docs/PHYSICS.md`. A +3.1 pcf density step moves |Z| ≈ 3 %; +1 °C moves it 2 %; +5 % fines moves it 29 %. The permittivity signature of density is 17× weaker than water's and can reverse sign in high-SSA clays (FACT).

3. **Is density identifiable?** Only conditional on soil-specific calibration. Cramér-Rao bounds (`analysis/identifiability.py`): universal 15–18 pcf; soil-family 10–18; project-specific 6–18 (physics inversion) or 1.5–2 pcf (empirical fit, identical conditions); oracle 0.2–0.4 pcf on sands, 1–1.6 lean clay, 1.1–3.4 fat clay. Frequency sweeps identify soil type, not density (1 → 40 frequencies: 16.1 → 14.5 pcf). Degeneracy search (`analysis/degeneracy_search.py`): 3–5 pcf density differences are cancelled within single-measurement noise (χ²/N ≤ 0.7, mostly ≤ 0.004) by −20 % pore EC, −0.15 in ε_s, +1 °C.

4. **What does calibration buy, and what does field drift cost?** `analysis/calibration_transfer.py` reproduces the Purdue TDR method's published sand constants and its 1.5–2 pcf best case, then shows ×0.7–×2 pore-water EC → 1.5–16 pcf, 10 °C uncorrected → 5–20 pcf, ±3 % fines → 5–35 pcf. → `docs/CALIBRATION.md`: the only strategy reaching acceptance grade uses multiple companion nuclear/sand-cone tests per soil — the burden the market already rejected.

5. **Are electronics the problem?** No, but they are not free. Compacted soils are conductors below 10–100 MHz (loss tangent > 1), so the AD5940-class AFE (≤ 200 kHz) cannot see permittivity; an RF sampling channel and a rigid guarded 4-electrode head are needed. With the soil perfectly known, ±1 °C bulk temperature uncertainty alone costs ≈ 3 pcf; the instrument floor is 3–8 pcf (4E) / 12–22 pcf (2E) (`analysis/electronics_mc.py`). → `docs/ELECTRONICS.md`.

6. **Which architecture is best?** Eight evaluated and ranked in `docs/SENSOR_ARCHITECTURES.md`. Best *electrical* route to absolute density: rigid 4-pin swept impedance with inserted thermistor (A2) — still 3–8 pcf under field drift. Higher-scoring architectures change the product: relative compaction meter (A7), electrical moisture + mechanical density (A6), mini-LWD + moisture (A8).

7. **Does the record agree?** Yes. `research/R1`, `R2`: EDG/SDG/MDI across a dozen DOTs and the Army Corps — uncorrected R² 0.17–0.24, calibrated 2.7–10 pcf, "banding," pass/fail agreement 39.8 %; NCHRP 456 consensus against recommending any non-nuclear density device; no state accepts D7830/D7698/T 399 for soils; D7830 Table 2 dry-density repeatability 3.9–5.0 pcf on sand; Troxler's EGauge kept a gamma source and had its *electrical moisture* probe rejected by Iowa DOT. → `docs/ASTM_GAP_ANALYSIS.md` separates instrument capability, test-method conformity (achievable, cheap) and agency acceptance (not granted in 13 years).

8. **Does IP block it?** The core method is public domain (expired US 6,963,205; 7,219,024; 7,040,145; 8,011,248 — verify). One active patent reads on everything that works (EDG LLC US 11,041,796, "empirically derived correlations for the type of the porous material"), likely anticipated but unresolved; Troxler 8,984,946 cl. 11 (EM + temperature) to 2028 needs verbatim text; TransTech's active claims are avoidable with real design changes. → `docs/PATENT_LANDSCAPE.md` (for counsel) and `research/R3_patent_research.md` (verbatim claims).

9. **Do the economics rescue it?** Unit margin at $999 is fine (fully loaded COGS $270–380 at 1,000/yr, `docs/BOM.md`), but the business is not: a $2–4k EDG clone exists and did not change adoption; the fixed costs (validation, DOT trials, standards, IP, software) are those of a $10k product; the customer still needs the reference instrument for companion tests. → `docs/COMPETITOR_TEARDOWN.md`.

10. **What can fail in the field, and can the gauge tell?** `docs/FMEA.md`: 22 modes; the highest-RPN electrical-specific modes (calibration mismatch, temperature, conductive soil, wet surface) err in the false-PASS direction and are only partially self-detectable via a spectral same-soil gate whose real detection power is unknown.

11. **What is the cheapest decisive test?** `docs/EXPERIMENT_V0.md`: 3 soils, 5 Proctors, ≈ 46 compacted states, ≈ 140 placements, AD5940 eval + NanoVNA + thermistors (≈ $450), drive-cylinder/oven/nuclear ground truth, pre-registered PASS/FAIL thresholds (kill if baseline RMSE > 3 pcf, or if two of {pore-EC, temperature, fines} perturbations shift ρ_d ≥ 3 pcf undetected). Also answers the go/no-go for pivot P1 (relative mode) and the moisture-only accuracy.

12. **Verdict and pivots.** `docs/EXECUTIVE_VERDICT.md`: D — KILL IT as specified, with the strongest counter-argument stated first; three pivots (relative compaction meter; electrical moisture + mechanical density; modulus + moisture handheld) each defined as a separate hypothesis with its own unknowns.

## Repository layout

```
Fable/
├── README.md                       ← this file (reasoning chain)
├── docs/
│   ├── EXECUTIVE_VERDICT.md        ← decision, strongest counter-argument, pivots
│   ├── PHYSICS.md                  ← WS1: first principles, identifiability, confounders
│   ├── SENSOR_ARCHITECTURES.md     ← WS2: eight architectures, ranked
│   ├── ELECTRONICS.md              ← WS3: parts, prototype architecture, uncertainty budget
│   ├── CALIBRATION.md              ← WS5: strategies A–E, minimum burden, value proposition
│   ├── VALIDATION_PLAN.md          ← WS6: metrics, false-pass/false-fail, sample sizes
│   ├── PATENT_LANDSCAPE.md         ← WS7: claim charts for counsel
│   ├── ASTM_GAP_ANALYSIS.md        ← WS8: D7830-25 requirement by requirement
│   ├── COMPETITOR_TEARDOWN.md      ← WS9: cost stack, why $999 doesn't change the market
│   ├── EXPERIMENT_V0.md            ← WS10: the cheapest decisive experiment
│   ├── BOM.md                      ← WS11: V0 / V1 / production BOMs
│   └── FMEA.md                     ← WS12: 22 failure modes with auto-detectability
├── analysis/                       ← WS4 + WS6 executable code (Python 3, numpy/scipy/pandas/matplotlib)
│   ├── soil_models.py              ← forward model: CRIM + Archie/Rhoades + MW/bound-water dispersion + electrodes
│   ├── identifiability.py          ← Fisher information / Cramér-Rao bounds by calibration regime
│   ├── calibration_transfer.py     ← Purdue-style two-observable calibration under field drift
│   ├── degeneracy_search.py        ← finds spectrally indistinguishable soils 3–5 pcf apart
│   ├── electronics_mc.py           ← instrument-floor Monte Carlo (soil model perfect)
│   ├── acceptance_stats.py         ← false-pass/false-fail at 95 % Proctor; validation metrics; sample size
│   ├── make_figures.py, run_all.py, requirements.txt
│   ├── results/*.csv               ← every number quoted in /docs (11 files incl. acceptance_proctor.csv)
│   └── figures/*.png               ← fig0 loss tangent … fig5 instrument floor
└── research/                       ← source memos from the literature/patent/market sweeps (with URLs)
    ├── R1_astm_standards_research.md
    ├── R2_incumbents_and_market_research.md
    ├── R3_patent_research.md
    └── R4_physics_literature.md
```

## Reproducing the analysis

```
cd Fable/analysis
pip install -r requirements.txt
python run_all.py            # ~5 min (electronics Monte Carlo at n_mc=60); add --skip-mc for ~1 min
```
`results/electronics_mc.csv` shipped here was generated with `n_mc=150` (~9 min). Random seeds are fixed. The instrument-only Cramér-Rao cross-check quoted in ELECTRONICS §4 and PHYSICS §2.4 is `instrument_only()` in `identifiability.py` → `results/identifiability_instrument_only.csv`.

## Model caveats (read before quoting a number)

- `soil_models.py` is a synthesis of published relationships (CRIM/Roth 1990; Archie and Rhoades per Friedman 2005; Malmberg-Maryott water permittivity; Cole-Cole dispersions per Wagner 2007 / Chen & Or) with ASSUMPTION parameters (bound-water permittivity 20, Maxwell-Wagner geometric factor 8 and strength coefficients, surface-conductivity scaling, double-layer capacitance). It is meant to expose the *structure* of the inverse problem, and it reproduces the Purdue method's published sand constants and best-case accuracy, but it is not validated on the soils in question. EXPERIMENT_V0 §6 re-fits its assumption parameters.
- The clay ±0.03 perturbation for clean sand in `calibration_transfer.csv` (> 100 pcf) is exaggerated by the step-like onset of the Rhoades surface term; use the SM/CL/CH rows.
- Electronics noise (0.3 %/0.3° to 10 MHz, degrading to 1 %/1° at 100 MHz) is an optimistic ASSUMPTION for a calibrated commodity front end; the Monte Carlo brackets it with 1 %/1° and 0.1 %/0.1° cases.
- All price figures in BOM.md and COMPETITOR_TEARDOWN.md are estimates unless marked FACT with a source.

## Things we could not verify (consolidated UNKNOWN list)

Full text of ASTM D7830-25 (what changed vs -14(2021)e1; apparatus clause; report list; any verification tolerance); D6780 and D2216 precision statements; SDG 200 / EGauge / new nuclear gauge list prices; SDG/EDG unit volumes; independent field evaluation of the Humboldt EDGe; maintenance-fee status of US 11,041,796 and expiration confirmation of the Troxler 2005 family; verbatim text of Troxler 8,984,946 cl. 11; outcome of InstroTek v. TransTech; Zorn/Kessler LWD and photogrammetric-volume patents; within-project variability of pore-water EC and fines in real earthwork; the IEEE TGRS 2018 broadband "saturation and porosity" paper; Peplinski 1995 coefficient verification; iron-oxide/magnetic effects.
