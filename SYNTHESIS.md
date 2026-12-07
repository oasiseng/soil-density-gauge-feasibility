# Synthesis — two independent studies, one physics, two verdicts

Both studies (`studies/fable`, `studies/sol`) were produced on 2026-08-31 from the identical brief (`brief/ORIGINAL_BRIEF.md`) by two separate AI-assisted sessions with independent literature, patent and market research, independent forward models and independent code. Neither saw the other's work. This document lines them up. Where they agree, treat the finding as robust to modelling choices. Where they disagree, the disagreement itself is information.

Labels follow both studies: **FACT** (sourced) · **INFERENCE** · **ASSUMPTION** · **UNKNOWN**.

---

## 1. Where they agree (robust findings)

### 1.1 Physics: density is a second-order effect on electrical observables

| Quantity | Fable | Sol |
|---|---|---|
| Direction of the argument | CRIM/Archie/Rhoades forward model + Fisher information | Synthetic phase/EM/thermal/impact forward model + Jacobian/condition number |
| Density vs water leverage on permittivity | ∂√ε/∂ρ_d ≈ 0.47 per g/cm³ vs ∂√ε/∂θ ≈ 7.9 per m³/m³ — **17:1** | Water +0.5 pt moves the EM vector 4× more than density +10 kg/m³ (2.6 vs 0.64 noise units), cosine with density ≈ 1.00 |
| Confounders that mimic density | pore-water EC, bulk temperature, clay/CEC, solid permittivity ε_s, mixing exponent | pore EC (+10 % = 4.3× a 10 kg/m³ density step), temperature (+1 °C = 1.5×), water; contact factor is the only direction *not* collinear with density |
| Does a frequency sweep add a density axis? | No: 1 → 40 frequencies, project-specific bound 16.1 → 14.5 pcf | No: "multi-frequency samples are correlated observations of those processes, not automatically independent equations"; median Jacobian condition number 181,584 |
| Degenerate pairs | 3–5 pcf differences cancelled within single-measurement noise by −20 % pore EC, −0.15 ε_s, +1 °C | Silty sand 1910 kg/m³ vs sandy silt 1801 kg/m³ (**6.9 pcf apart**) at 0.83 noise units apart |

INFERENCE (both): density is identifiable **only conditional on** soil-specific calibration; machine learning interpolates a calibration but cannot create a missing independent observable.

### 1.2 Accuracy required vs accuracy available

| | Fable | Sol |
|---|---|---|
| Required total 1σ for useful pass/fail at 95 % Proctor (120 pcf MDD) | ≤ 1–1.5 pcf (13–18 % false pass of deficient lifts without guard band; guard band → 31–48 % false fail) | **0.73 pcf** for P(pass \| true RC = 94 %) ≤ 5 % unguarded; 1.03 pcf for ≤ 1 % at 93 % |
| At 3 pcf (calibrated EDG/SDG class) | 29 % false pass of deficient lifts; guard-banded 75 % false fail | "credible low-cost target" 2.4 pcf combined: 34 % false pass at true 94 %, guard band 2.9 % RC → 79 % false fail at true 96 % |
| Needed decision logic | guard band or accept the false-pass rate | **PASS / FAIL / INCONCLUSIVE** three-way zones; inconclusive band 3.9 % RC wide at σ = 1 % RC |
| EM-only, project-specific calibration, identical conditions | 1.5–2.0 pcf (empirical two-observable fit) | — |
| EM-only, project-specific, realistic | 3–8 pcf (field drift); 6–18 pcf (physics inversion with residual priors) | **6.5 pcf** (synthetic project-specific), 8.7 pcf leave-one-soil-out, 7.7 pcf pooled |
| Nuclear gauge reference | 0.26–0.46 pcf repeatability (D6938, FACT) | same |

INFERENCE (both): the gap between what electrical measurement delivers under realistic calibration and what the decision needs is a factor of 3–6, not a factor of 1.2 that better electronics or firmware could close.

### 1.3 Calibration and the value proposition

Both rank the five strategies identically: universal — reject; soil-family — screening prior at best; project-specific (Proctor-mold electrical calibration) — the *minimum credible* route; one-point field verification — insufficient alone (removes mean bias, not slope/water interaction); multiple physical references — the only defensible route and the one the market rejected. Both conclude the calibration burden erases the "instant gauge" proposition; Sol frames it as "the commercial unit is hardware + fixture + reference tests + calibration software + qualified operator + uncertainty policy."

### 1.4 Electronics and cost

Both: the AD5940-class AFE ($6–12) is the right low-frequency 4-terminal impedance engine and is *not* the accuracy bottleneck. Fable adds a constraint Sol does not state explicitly: compacted soils have loss tangent > 1 below ~10–100 MHz, so the AD5940's 200 kHz ceiling cannot see permittivity at all in most fills; an RF (≥ 30–100 MHz) channel is needed for the dielectric leg, and that channel plus a rigid guarded electrode head is where the $300 COGS target breaks. Sol notes the AD5940 "cannot reproduce the EDGe's advertised sweep to 40 MHz." Fable's V0 electronics ≈ $435–485; Sol's ≈ $470 ($470–650 with contingency). Both: fully loaded production COGS approaches $300 only at meaningful volume; both: unit margin is not the business problem.

### 1.5 Standards and acceptance

Both distinguish instrument capability, test-method conformity and agency acceptance; both forbid "ASTM approved"; both note D7830-25's full text was not accessible and must be purchased. Sol adds ASTM D8153-22 (dielectric sensing is a *volumetric water* method that requires independent bulk density for dry density — FACT, a standard's own framing of the identifiability problem) and D5080, D7380, D6758, D5874, E2583 for the stiffness alternatives.

### 1.6 Patents

Both: the core method is public domain (US 6,963,205; 7,219,024; 7,040,145 expired); TransTech's active families (sheathed pins '893; planar/backer '922/'920/'565; reference-channel electronics '616/'155/'040/'101; tomography '052; crossed geometry '900; '061) are avoidable with real, non-cosmetic changes; nothing may be frozen before counsel's element-by-element charts. Both flag EDG LLC US 11,041,796 as active and material.

### 1.7 Field record

Both cite the same primary evaluations (ERDC TR-13-27/-13-20/-16-28, NCHRP Synthesis 456, Vermont, Nebraska, Delaware, Idaho, Kentucky, Iowa, TxDOT) to the same effect, and both correct the brief's premise that the Troxler EGauge 4590 is an impedance device (it uses a 90 µCi Cs-137 source; only its moisture probe is dielectric — FACT).

## 2. Where they disagree

### 2.1 The verdict letter

**Fable: D — KILL IT (as specified).** The product defined in the brief — non-destructive, electrical, absolute ρ_d for acceptance, $999 — fails on physics-conditional-on-calibration, and the calibration that rescues it destroys the proposition. The pivots are different products, each needing its own go/no-go; the ~$750 experiment is offered as kill-confirmation for founders who need to see it, and to answer the pivots' first questions.

**Sol: B — BUILD THE EXPERIMENT ONLY.** EM-only universal density is rejected identically, but two channels EM lacks — **heat-pulse volumetric heat capacity** (C_v ≈ ρ_d·c_s + θ·ρ_w·c_w, in which solid mass appears *directly*) and **instrumented impact** (stress-strain response) — are physically independent equations that "no reviewed evidence directly tests in this controlled low-cost combination," and a ~$470 pre-registered experiment costs less than one incumbent instrument.

### 2.2 Why the two positions are both defensible — and what would settle it

The heat-pulse idea is a real contribution: it is the only inexpensive non-destructive observable either study found in which dry density enters *additively* rather than through a weak (1−φ) factor. But Sol's own first-order budget for it is **6.5 pcf** (2 % heat-capacity, 0.01 m³/m³ water, 4 % solid-specific-heat uncertainty), dominated by solid heat capacity c_s (47 % of variance), and reaching 1 pcf would need c_s to ±0.5 % and θ to ±0.0018 m³/m³ — the latter being 5× better than the best soil-specific dielectric calibrations reported. Published heat-pulse/TDR density work is at 0.08–0.12 Mg/m³ (5–7.5 pcf; Peng et al. 2022, FACT). Fable's reading: this is a 4–6× gap of the same kind as the EM gap, with the same cure (project-specific calibration of c_s), and so it re-creates the calibration-burden problem rather than escaping it. Sol's reading: the gap is unmeasured on compacted construction states after project calibration, and measuring it is cheap.

The impact channel: Sol's synthetic model gives EM + impact a project-specific RMSE of **2.2 pcf** (vs 6.5 EM-only), but Sol is explicit that this is a constructed favourable case and that "there is no unique inversion from one impact waveform to dry density"; ASTM D6758/D5874 warn stiffness–density relationships are material/moisture/procedure specific; Idaho found *no* correlation between GeoGauge stiffness and dry density and FHWA 2024 found roller ICMVs "very weakly" correlated with dry density (FACT, cited in Fable). Fable therefore treats impact as a **pivot to a different acceptance quantity** (modulus + moisture, which agencies are moving toward), not as a density observable. Sol agrees on the product framing ("performance channel … must never imply that a high modulus proves a density pass") but keeps it in the density experiment as a covariate.

**What settles it:** running the experiment in `OPEN_QUESTIONS.md`. Specifically, Sol's Phase-1 interim gate — *if the density response at fixed known soil and water is smaller than the full-remount variation, stop that channel* — applied to the thermal channel, is the single measurement that decides between B and D. Fable predicts it fails on the c_s and θ terms; Sol says nobody has checked.

### 2.3 Smaller differences worth noting

- **'796 claim scope.** Fable quotes claim 1 verbatim: electrodes + input signals + response signals + "comparing … to one or more empirically derived correlations for the type of the porous material under test" — no lab, mold or Proctor limitation in the independent claims, hence "reads on every architecture that works." Sol's gist ("laboratory impedance readings on Proctor-mold states … then field application") reflects the specification/dependents, not claim 1. Counsel should work from the verbatim text in `studies/fable/research/R3_patent_research.md`.
- **Photogrammetric hole-volume pivot.** Fable listed photogrammetry IP as UNKNOWN; Sol found active families **US 9,273,951** and **US 10,125,464** (Troxler / U.S. Army) and the ERDC TR-18-6 field spread (3.6–4.3 pcf SD after outlier removal). Both therefore route the direct-measurement pivot to *non-optical* volume methods; Sol's budget shows hole volume is 94 % of that route's variance and needs ≤ 0.6 % 1σ for a 1 pcf target.
- **GPR.** Sol found **US 12,241,885** (UWB/FMCW GPR, moisture/material modes, calibration curves, density output; adjusted expiry 2034) — a "just use cheap radar" pivot is not IP-clean.
- **Temperature.** Fable quantifies bulk-temperature knowledge as the largest instrument-side lever (±1 °C → ≈ 3 pcf with everything else perfect; 10 °C uncorrected → 14–20 pcf); Sol treats temperature as an essential nuisance measurement with +1 °C ≈ 1.5× a 10 kg/m³ density step. Consistent; Fable is more specific about the IR-surface vs inserted-thermistor distinction (D7830 requires only the former).
- **Relative-compaction mode.** Fable's top-ranked pivot — a fixed-electrode meter reporting *change* per roller pass, where soil constants cancel and the oracle bound (0.2–0.4 pcf-equivalent on sands) applies to the difference — does not appear in Sol. It is untested and is included in the merged experiment as Q6.
- **Two- vs four-electrode.** Both insist on four-terminal; Fable quantifies the penalty (2E instrument floor 12–22 pcf vs 4E 3–8 pcf).
- **Sample size.** Fable: n ≈ 29 pairs per soil to demonstrate RMSE ≤ 2 vs ≥ 3 pcf (α 0.05, power 0.9). Sol: 81 specimens Phase 1 (3 soils × 3 densities × 3 waters × 3 replicates), 108 with a fat clay. Compatible.

## 3. Consolidated numbers (use these)

| Quantity | Value | Source |
|---|---|---|
| Decision requirement, total 1σ | 0.7–1.5 pcf | both |
| Nuclear gauge repeatability | 0.26–0.46 pcf (DT) | ASTM D6938 |
| Proctor reference reproducibility (multilab d2s) | 2.3–3.9 pcf (D698), 3.4 (D1557) | ASTM |
| Electrical, project-calibrated, identical conditions | 1.5–2 pcf | Fable model; Purdue ±3 % |
| Electrical, project-calibrated, field drift | 3–8 pcf (Fable) / 6.5 pcf (Sol) | both |
| Electrical, universal | 8–18 pcf | both; field record R² 0.17–0.24 |
| Thermal heat-capacity route, first-order | 6.5 pcf | Sol; literature 5–7.5 pcf |
| Direct mass–volume route with 1.5 % volume error | 1.6 pcf (hole volume = 94 % of variance) | Sol |
| Photogrammetric hole volume, field | 3.6–4.3 pcf SD | ERDC TR-18-6 |
| Instrument floor, soil perfectly known, T ±1 °C, 4E | 3–8 pcf | Fable MC |
| V0 experiment hardware | $435–650 | both |
| Fully loaded production COGS at 1,000/yr | $270–380 | Fable; Sol "approaches $300 only at volume" |

## 4. What both studies would tell a founder

1. Do not build the $999 electrical density gauge described in the brief. Not because the electronics are hard, but because the quantity you want is not in the signal without calibration you cannot afford to require.
2. If you must spend money, spend ≤ $750 on the merged experiment in `OPEN_QUESTIONS.md`, with the stop rules written down first. It answers the thermal-channel question (Sol's B) and the relative-mode and moisture-only questions (Fable's pivots) at the same time.
3. The honest products in this space are: a **relative compaction meter** for contractors; a **direct mass–volume–moisture** kit with an electrical moisture probe and a *non-optical* volume method; and a **modulus + moisture** handheld aligned with where agency specifications are moving. Each is a different company from the one in the brief.
4. Resolve EDG LLC US 11,041,796 (fee status → file wrapper → invalidity or licence) before any of the electrical routes; obtain Troxler US 8,984,946 claim 11 verbatim before fusing temperature or impact with EM.

---

## 5. Addendum 2026-12-07 — a third study (`studies/fable2`)

`studies/fable2` accepts §1 in full (no cheap indirect sensor reads ρ_d without soil-specific calibration) and changes the question instead: the acceptance quantity is a *ratio* of two densities of the same soil, and a ratio can be measured without knowing either density.

- **Method.** Drive a 4.000 in. tube, read the in-place column length H; recompact the same soil in the same tube at Proctor energy across a few measured water steps; RC = h_min / H. Mass, water content, Gs, mineralogy, pore EC and temperature cancel. FACT anchors: Ontario's constant-dry-weight test (1968) and Vermont's 1981 evaluation (127 side-by-side tests, SD 1.2–1.7 % vs Proctor-based RC; paired Proctors SD 1.8 %); ASTM D5080 / Hong Kong GEO 373 (271 pairs, mean +0.32 %, SD 2.22 %).
- **Modelled performance (ASSUMPTION-driven, unmeasured).** Central RMSE 1.3 % RC per test (≈ 1.6 pcf-eq.), 0.9 % for the mean of three; bias negative (conservative). At a 95 % spec, three tests averaged: 4 % false pass / 15 % false fail, vs 13–20 % / 7–12 % for a gauge divided by a best-case-to-typical lab Proctor. Main unsafe mode: under-delivered hammer energy (15 % low → 12 % false pass).
- **Scope limits.** D2937 soil limits (no gravel, organics, very hard or non-retaining soils); reuse of compacted soil is contrary to D698, so this is not a D698 test; clean fine sand (core retention) is the first UNKNOWN.
- **Relation to the earlier pivots.** It is a sharper form of Fable's P2 / Sol's direct mass–volume route: the volume-measurement bottleneck that dominated those budgets (94 % of variance in Sol's) is removed by making the hole volume and the mold volume the same cross-section.

| | Fable | Sol | Fable2 |
|---|---|---|---|
| Verdict | D | B | C (pivot: direct ratio), bench test first |
| What it measures | electrical observables | EM + thermal + impact | h / H in one tube |
| Soil calibration needed | yes (fatal) | yes | none |
| Next spend | ≤ $750 kill experiment | ≈ $470 hybrid experiment | ≈ $150, 1–2 days, `studies/fable2/README.md` §9 |
