# PHYSICS — What electrical measurements of compacted soil can and cannot tell you about dry density

**Labels:** FACT (sourced) · INFERENCE (derived from facts, assumptions stated) · ASSUMPTION (a choice we had to make) · UNKNOWN (unresolved).
**Sources:** primary literature summarized in `research/R4_physics_literature.md`; simulation code in `analysis/soil_models.py`, `analysis/identifiability.py`, `analysis/degeneracy_search.py`, `analysis/calibration_transfer.py`. Every number below can be regenerated with `python analysis/run_all.py`.

---

## 1. The quantities of interest and how they relate

Construction compaction QC needs **dry density ρ_d** and **gravimetric water content w**. The gauge can only ever sense the *volumetric* state of the soil: porosity φ, volumetric water content θ, and the solid volume fraction (1−φ). These are linked by

- φ = 1 − ρ_d/ρ_s (ρ_s ≈ 2.65 g/cm³ for most silicate soils; FACT)
- θ = w·ρ_d/ρ_w
- wet density ρ_wet = ρ_d(1+w)

So the two things the spec cares about, ρ_d and w, are folded into the soil's electrical response only via θ (dominant) and (1−φ) (weak). This algebra is the root of the problem: **a denser soil at the same gravimetric water content has more water per unit volume**, so most of the "density signal" a permittivity sensor sees is actually water.

## 2. Which electrical properties change with what

### 2.1 Real permittivity ε′ (the "dielectric" observable)

FACT. The refractive-index (CRIM/Birchak) mixing model, ε^α = θ·ε_w^α + (1−φ)·ε_s^α + (φ−θ)·1, α ≈ 0.5, with ε_w ≈ 80 (20 °C), ε_s ≈ 4–9 depending on mineralogy (quartz ~4.5, feldspars ~6, calcite ~8), fits many soils with RMSE < 0.02 m³/m³ in θ (Roth et al. 1990). The Dobson/Peplinski, Malicki, Ju and Zhao models add explicit bulk-density terms; Malicki's form θ = (√ε − 0.819 − 0.168ρ_b − 0.159ρ_b²)/(7.17 + 1.18ρ_b) shows that a TDR probe calibrated at ρ_b = 1.5 and used at 1.7 g/cm³ misreads θ by +0.02 m³/m³ (USDA-ARS restatement). Topp (1980) has no density term at all and fails outside 1.2–1.4 g/cm³.

INFERENCE (from CRIM with α = 0.5, ε_s = 5, ε_w = 80, ρ_s = 2.65):

- ∂√ε/∂ρ_d at fixed θ = (√ε_s − 1)/ρ_s ≈ **0.47 per g/cm³**
- ∂√ε/∂θ = √ε_w − 1 ≈ **7.9 per m³/m³**
- Ratio ≈ 17:1. A +0.1 g/cm³ (+6.2 pcf) density change at fixed θ produces Δε ≈ +0.24 to +0.39 (2–4 %), indistinguishable from Δθ ≈ +0.006 m³/m³.
- At fixed **gravimetric** w (the QC case), +0.1 g/cm³ gives Δε ≈ +0.65 to +1.4 (8–10 %), but two-thirds of that is the extra water carried along.

INFERENCE. To resolve ρ_d to ±2 pcf (±0.032 g/cm³) from permittivity alone at fixed θ, one needs ε known to ≈ ±1 % **and** θ known independently to ±0.002 m³/m³. No field soil model is that good. That is why every working method adds a second observable.

FACT (important hazard). For high-specific-surface clays the sign of ∂ε/∂ρ_d at fixed water content **reverses** above SSA ≈ 122–147 m²/g (Acta Geotechnica 2019), because bound water (ε ≈ 9–37) replaces free water as density increases. A universal model cannot even assume the direction of the density effect.

### 2.2 Conductivity σ (the "resistivity" observable)

FACT. Archie: σ_b = σ_w·φ^m·S^n (+ σ_s), m ≈ 1.3–1.8, n ≈ 1.5–2.5 for soils (Friedman 2005). Rhoades 1989 dual-pathway: σ_b = f(θ_s, θ_ws, EC_ws, EC_s) + (θ_w−θ_ws)EC_w, with surface term EC_s (dS/m) = 0.0247·%clay − 0.0236. Friedman's ranking of influences: (1) water content and pore-water salinity, dominant; (2) porosity/bulk density, "secondary but significant"; (3) clay/CEC, especially at low salinity; (4) particle shape; (5) temperature ≈ 2 %/°C; (6) PSD breadth; (7) cation composition.

INFERENCE (Archie with m = 1.5, n = 2): at fixed θ, σ ∝ φ^(−0.5)·θ²·σ_w. A +0.1 g/cm³ compaction changes σ by ≈ +6 %; a 10 % change in θ changes it by +21 %; a 10 % change in σ_w changes it by +10 %; a 3 °C change in temperature changes it by ≈ 6 %; a 5-point change in clay fraction changes it by tens of percent via σ_s. **Density is the weakest lever on σ by a wide margin.** Our forward model reproduces this: +3.1 pcf → −3.0 % |Z|; +5 °C → −10.5 %; clay +0.05 → −29 %; pore EC ×1.2 → −1.2 % (`results/sensitivity_table.csv`).

### 2.3 Frequency dependence (does a sweep add a density axis?)

FACT. Mechanisms and bands: electrode polarization/contact impedance below ~1–10 kHz (two-electrode); Stern-layer and Maxwell-Wagner induced polarization from ~1 Hz to ~100 kHz whose normalized chargeability scales with CEC·(1−φ) and surface conductivity (Revil 2017; GJI 2026, 400 samples); Maxwell-Wagner and bound-water relaxations at 1 MHz–1 GHz whose strengths scale with water content, clay/CEC and salinity (Wagner 2007; Kelleners 2005: bentonite ε′ > 300 at 10 MHz vs ~80 above 500 MHz). The one broadband study that tried to recover porosity notes porosity and solid-phase permittivity "remain correlated parameters difficult to decouple" (Schmidt et al. 2025). No published work demonstrates density extraction from a sweep independent of a soil-specific model (UNKNOWN: the IEEE TGRS 2018 "saturation and porosity" paper could not be accessed).

INFERENCE from our Fisher-information analysis (`results/identifiability_sweep.csv`): under PROJECT-SPECIFIC priors, going from a single 3 MHz point to a 40-point 1 kHz–100 MHz sweep improves the dry-density bound from 16.1 to 14.5 pcf — essentially nothing. Under the ORACLE regime (soil fully known) the sweep helps a great deal (3.05 → 0.22 pcf) because it averages down instrument noise. **The sweep's information is about the soil's electrical type (clay, salinity), not about density.** Its legitimate role is diagnostic: to detect that the soil in front of the gauge is not the soil that was calibrated.

FACT + INFERENCE (a point the electronics must respect). Compacted construction soils have σ ≈ 0.01–0.3 S/m and ε′ ≈ 10–30, so the loss tangent σ/(ωε₀ε′) exceeds 1 until roughly 10 MHz (clean sand) to 100+ MHz (clays) — see `figures/fig0_loss_tangent.png`. Below that, the soil is a resistor with a small capacitive phase and the permittivity, which carries what little density information exists, is only accessible through phase angles of a few degrees. This is why the Purdue method uses TDR (GHz), the SDG sweeps to 40 MHz, and the 3 MHz EDG relies on the capacitance/resistance *ratio*. A commodity 200 kHz impedance AFE cannot see permittivity in most compacted soils at all (ELECTRONICS.md).

### 2.4 Temperature

FACT. σ: ≈ +2 %/°C (Friedman 2005; Sheets–Hendrickx/Corwin–Lesch models, Ma et al. 2011). INFERENCE: ε_w ≈ −0.36/°C at 20 °C, the derivative of the Malmberg & Maryott (1956) polynomial used in `soil_models.py`. High-clay soils show ε′ *increasing* with T at 50 MHz (Seyfried/USDA Hydra Probe report) — bound water and MW effects.

INFERENCE (`identifiability.py` cross-check, printed in the analysis log): with the soil otherwise perfectly known, a ±1 °C uncertainty in *bulk* soil temperature alone limits ρ_d to ≈ 3 pcf (1σ); ±0.2 °C gives ≈ 0.7 pcf. D7830 requires an IR *surface* thermometer good to ±0.5 °C; surface-to-150 mm gradients of several °C are routine on a sunny lift (ASSUMPTION based on ordinary soil thermal behaviour, no source). Calibration-transfer simulation: 10 °C uncorrected = 14–20 pcf bias on SP/SM/CL and 4.7 pcf on CH; a 2 %/°C correction repairs sands and lean clay but overshoots fat clay by ~10 pcf because the permittivity term has its own temperature dependence (`results/calibration_transfer.csv`).

### 2.5 Salinity / pore-water conductivity

FACT. σ_b is directly proportional to σ_w in the pore pathway; ε′ below ~100 MHz rises with σ_b through Maxwell-Wagner polarization (Hilhorst 2000: ε′_b linear in σ_b at 30 MHz). The Purdue investigators state that lab-calibrated conductivity constants "do not generally correspond to the field condition" (FDOT BD544-19). A 2024 study on tailings found a 3 ppt salinity difference gives ~5 % dry-density error with an EDG (MDPI Minerals 2024).

INFERENCE (`calibration_transfer.py`): pore EC ×0.7 (rain dilution) → 1.5–4.9 pcf RMSE; ×1.5 → 2.8–8.2 pcf; ×2.0 (different water source, irrigation return, de-icing salt, marine fill) → 3.9–15.9 pcf. Construction-fill pore-water EC ranges are UNKNOWN from the literature search; 0.05–0.5 S/m is our ASSUMPTION for non-saline sites.

### 2.6 Mineralogy / clay / CEC

FACT. Surface conductivity scales with CEC and (1−φ) (Revil 2017); bentonite relaxation strength 45–130 vs kaolin/illite 9–25 (Schmidt 2025); the SDG's own developers found their model "sensitive to the specific surface area of the material," which is why the gauge demands 13 index-property inputs (TransTech white paper). ERDC found plastic limit (r = 0.81) and PI (r = 0.68) predicted SDG error across 16 fine-grained soils.

INFERENCE (`calibration_transfer.py`): a ±0.03 change in clay fraction between the calibrated borrow and the tested lift — ordinary borrow-pit variability — produces 5–6 pcf RMSE in a lean clay and 26–33 pcf in a silty sand (where the surface term is a large fraction of a small total conductivity). The SP case in that table (>100 pcf) is exaggerated by the step-like onset of surface conductivity in the Rhoades formula and should be read qualitatively.

### 2.7 Particle size, gravel, voids, contact

FACT. Fringing-field penetration depth ∝ electrode spacing and "there is a strong correlation between surface condition properties and sensor response" (Mamishev 2004). A fringing-field grain sensor saw an 8.1 % capacitance change from compaction alone (McIntosh & Casada 2008). MDI/TDR limited to ≤30 % retained on No. 4 and ¾ in max particle; SDG manual: surface must be smooth and unit must not rock; D7830 lists large air voids, oversize particles, and compaction < 80 % as interferences. TDR sensitivity is concentrated near the rods and air gaps at the rod bias the reading (Knight 1992; Ferré 1996/98).

INFERENCE. Since the density signature at fixed θ is only 2–4 % of ε′, near-surface loose material or a 1 mm air gap under a plate, or a gap around an inserted pin, changes the sensed permittivity by far more than a 3 pcf density change. Surface-coupled capacitive sensing is therefore intrinsically the least favourable geometry for *density* (though attractive for speed); inserted pins trade this for insertion disturbance and contact impedance.

## 3. Is dry density identifiable? The formal answer

Observables at each frequency: |Z(f)| and phase(f), i.e., effective σ(f) and ε′(f), through an electrode geometry with cell constant k. Unknowns: ρ_d, w (or θ), σ_w, clay/CEC (σ_s, bound water), ε_s, α, T, k, parasitics, contact.

INFERENCE. Linearizing the mixing models:

- √ε ≈ 1 + (ρ_d/ρ_s)(√ε_s − 1) + θ(√ε_w − 1) + MW/bound-water terms(θ, σ_w, CEC, f)
- σ ≈ σ_w·θ^n·φ^(m−n) + σ_s(CEC, 1−φ), all × (1 + 0.02(T−25))

Density enters with coefficient ≈ 0.47/(g/cm³) in the first equation (versus 7.9 for θ) and through weak (1−φ) factors in the second. Every other term is multiplied by a soil-specific constant that varies by a factor of 2 (ε_s), 10 (σ_w) or 100 (σ_s) across real soils. Hence the Jacobian column for ρ_d is small and nearly collinear with the columns for θ, ε_s and σ_w. **Density is identifiable only conditional on those constants being pinned by calibration.** This is not a limitation of any algorithm; it is the structure of the forward physics, and no amount of machine learning can extract information that is not in the measurement.

Quantitatively (`results/identifiability_sweep.csv`, 4-electrode, 20-point sweep, optimistic 0.3 %/0.3° electronics; Cramér-Rao 1σ bound on ρ_d, i.e., the best any unbiased estimator can do):

| Calibration regime (what is known about the soil) | Clean sand SP | Silty sand SM | Lean clay CL | Fat clay CH |
|---|---|---|---|---|
| UNIVERSAL (nothing) | 17–18 pcf (= prior; no information) | 17–18 | 16–18 | 15.5–17 |
| SOIL FAMILY (USCS class + index tests) | 17–18 | 16–18 | 12–14 | 10–11 |
| PROJECT-SPECIFIC (Proctor-mold electrical calibration; σ_w ±25 %, clay ±0.02, ε_s ±0.15, k ±3 %) | 17–18 | 13–14.5 | 7–8 | 5.7–6.5 |
| PROJECT-TIGHT (σ_w ±10 %, clay ±0.01, ε_s ±0.1, k ±0.5 %, T ±0.5 °C) | 16–18 | 9–11 | 3.6–4.4 | 3.0–4.2 |
| ORACLE (every soil and instrument parameter exact) | 0.2–0.3 | 0.3–0.4 | 1.0–1.6 | 1.1–3.4 |

Three lessons. First, the physics *permits* nuclear-class precision on sands and lean clays (ORACLE 0.2–0.4 pcf SP/SM, 1.0–1.6 CL) — the electronics are not the bottleneck there; on fat clay even the oracle is 1.1–3.4 pcf because high conductivity buries the permittivity term. Second, the gap between ORACLE and PROJECT-TIGHT (3–18 pcf) is entirely the residual uncertainty in soil constants and geometry that no practical calibration removes. Third, clean sands — the easiest soils for TDR moisture — are the *worst* for density because ρ_d and w are perfectly anticorrelated in the observables (corr = −1.00): the gauge sees only θ.

### 3.1 Degeneracy demonstrated

`results/degeneracy_pairs.csv` (`degeneracy_search.py`): for four reference soils, a second soil whose dry density differs by −5, −3, +3 or +5 pcf can be found whose 20-point, 1 kHz–100 MHz magnitude-and-phase spectrum matches the reference to χ²/N ≤ 0.004 in 30 of 32 cases (≤ 0.08 and 0.68 in the two SM/SP +5 pcf project-level cases) — i.e., within 0.3 %/0.3° noise in a single measurement — using only project-level parameter freedom. Example (SP sand, reference ρ_d = 112.4 pcf, w = 10.0 %, σ_w = 0.020 S/m, ε_s = 4.60, T = 20 °C): the soil at **115.4 pcf** with w = 10.0 %, σ_w = 0.016 S/m (−20 %), ε_s = 4.46, T = 21 °C is indistinguishable. Example (CL, reference 109.3 pcf, w = 15 %, σ_w = 0.10): **114.3 pcf** with w = 15 %, σ_w = 0.080, clay 0.283 (vs 0.30), ε_s 4.85 (vs 5.0), T = 21 °C is indistinguishable. These are the cases physical testing must target: same borrow, different water source or a rain event, ±1 °C, ±2 points of fines.

### 3.2 The empirical two-observable method (Purdue / ASTM D6780) as the ceiling

FACT. √K_a·ρ_w/ρ_d = a + b·w and √EC_b·ρ_w/ρ_d = c + d·w, solved simultaneously for ρ_d and w (Siddiqui & Drnevich 1995; Yu & Drnevich 2004; US 7,040,145, expired). Reported: w within ±1 point, ρ_d within ±3 % with soil-specific constants (JTRP-2003/07); the developers themselves record that "small scatter in the predicted moisture content" produces a "huge change in the predicted value of the dry density" and that ±1 % scatter in w gives ≈ ±4.4 % error in ρ_d at w = 10 % (FDOT BC353-30).

INFERENCE. Our forward model, fitted the same way on a synthetic sand, returns a = 1.02, b = 7.83 — close to the published Florida-sand values a = 1.00, b = 8.50 — and a baseline (same soil, same water, same temperature, 1 % measurement noise) RMSE of 1.5–2.0 pcf across SP/SM/CL/CH. That is the ceiling: **with a perfect calibration transfer, an electrical two-observable method is a 1.5–2 pcf instrument.** The system is singular when b/a = d/c; its conditioning |ad − bc| is 0.2 for sand and 0.5 for clays, which is why the sand case amplifies noise most.

## 4. Confounding variables — explicit list, direction, magnitude

| Confounder | Acts on | Typical field range | Equivalent density error if uncorrected (INFERENCE from model) | Can the gauge sense it? |
|---|---|---|---|---|
| Bulk soil temperature | σ (+2 %/°C), ε_w (−0.5 %/°C), MW term | ±10 °C lab-to-field, several °C surface-to-depth | 1.5–2 pcf per °C (SP/SM/CL); 0.5 (CH) | Partly: inserted thermistor yes; IR surface no |
| Pore-water EC | σ ∝ σ_w; ε′ via MW | ×0.5–×2 across weather/water source | 3–16 pcf for ×0.7–×2 | Not separately from θ; only via low-f/high-f ratio if soil type fixed |
| Clay fraction / CEC / SSA | σ_s, bound water, MW strength | ±0.03 across a borrow | 5–6 pcf (CL), 25–35 pcf (SM) | Partly: spectral shape flags clay, not to ±0.01 |
| Solid permittivity ε_s | √ε intercept | 4.5–6 within one borrow (feldspar, carbonate, iron) | ~2 pcf per 0.1 at fixed θ by the CRIM algebra (§2.1); a two-observable empirical fit absorbs most of it (+0.2 in ε_s → 0.5 pcf bias, `calibration_transfer.csv`) | No |
| Mixing exponent α / structure | ε | 0.4–0.8 across soils; ±0.03 with compaction structure | ~1–2 pcf per 0.03 | No |
| Degree of saturation near optimum | θ, S^n | — | Couples w and ρ_d; this is the design intent, not a confounder per se | — |
| Air gaps / surface loose material | ε, k | mm-scale | > 3 pcf equivalents easily | Partly: contact-impedance check, repeat-placement scatter |
| Gravel / oversize | ε, σ heterogeneity, k | site-specific | Unbounded locally | Partly: multi-electrode consistency check |
| Electrode geometry / insertion depth (k) | |Z| ∝ 1/k | ±0.5 % rigid, ±2 % hand-driven pins | 0.5–0.9 pcf (0.5 %), 2–4 pcf (2 %) | Yes if a fixed 4-electrode array with insertion stop |
| Parasitic capacitance | high-f phase | ±2 pF hand/cable | 1–2 pcf | Partly: open/short/load standardization |
| Salts/contaminants, cement, lime, fly ash, organics, iron | σ_s, ε_s, MW | site-specific | Unbounded | Spectral anomaly detection only |

## 5. What the physics says a $999 product can and cannot be

INFERENCE.
1. **An absolute dry-density gauge without soil-specific calibration is not physically possible** to better than ~10–18 pcf (the UNIVERSAL and SOIL-FAMILY rows: 15–18 universal, 10–18 soil-family). This agrees with 20 years of DOT evaluations (R² 0.17–0.24 uncorrected; Nebraska EDG mean |Δ| 9.9 pcf).
2. **With project-specific calibration, the physics ceiling is ~1.5–2 pcf under identical conditions and 3–8 pcf under ordinary field drift** (temperature, pore water, borrow variability). This agrees with Delaware (2–3 pcf field RMSE, 3.6–3.9 pcf with mold-only calibration), Purdue (±3 %) and ERDC (R² 0.83–0.87 after correction).
3. **Nuclear-class precision (≤ 0.5 pcf) is reachable only if bulk temperature (±0.2 °C), pore-water EC (±5 %), clay fraction (±0.01), solid permittivity (±0.05) and geometry (±0.2 %) are all pinned at every test location.** No known field procedure does that, and the reference methods (Proctor multilab d2s 2.3–3.9 pcf) could not verify it if it were done.
4. **Electrical measurement is excellent for moisture** (θ to ±0.01 m³/m³ with soil-specific calibration, ±0.03 with a factory model — FACT, Campbell CS655 spec; the Purdue w within ±1 point) and for *relative* change at a fixed location with fixed electrodes (all soil constants cancel; the ORACLE row applies). Those two facts point toward the pivots in SENSOR_ARCHITECTURES.md and EXECUTIVE_VERDICT.md.

## 6. Unknowns that only physical testing can resolve

- Whether an inserted-thermistor bulk temperature plus a 2 %/°C correction actually holds the temperature-induced error below 1 pcf on clays (model says no for CH).
- The actual spread of pore-water EC across a single earthwork project over a season (no literature found).
- Whether the spectral-shape "soil fingerprint" can detect a 0.02 change in clay fraction reliably enough to *refuse* a measurement (the honest use of the sweep).
- The real repeatability of the cell constant for a spring-loaded rigid pin array driven into compacted fill (target < 0.5 %).
- Whether the ∂ε/∂ρ_d sign reversal (high-SSA clays) occurs within the CL/CH range of common fills.
