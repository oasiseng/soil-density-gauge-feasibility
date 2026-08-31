# Is Dry Density Identifiable from Multi-Frequency Electrical Impedance of Compacted Soil?
## A literature-grounded feasibility assessment for a sub-$1,500 non-nuclear compaction gauge

**Labeling convention.** FACT = stated in a source I fetched and cite. INFERENCE = my calculation or reasoning from cited facts (assumptions stated). UNKNOWN = I could not find or could not access a primary source. Where a paywall blocked full text, I say so and cite only what the abstract/landing page or a secondary report showed. My web-search budget ran out near the end (three planned searches on Or & Wraith 1999, aggregate permittivity, and Weller/Slater SIP were not executed); those gaps are marked.

---

## 0. Bottom line (read this first)

1. **Density is physically visible in permittivity, but weakly.** In the CRIM/Birchak refractive-index model, at *fixed volumetric water content* a +0.1 g/cm³ change in dry density changes bulk permittivity by only ≈ +0.23 to +0.40 (≈2–4 %), and that change is indistinguishable from a +0.006 m³/m³ change in water content (INFERENCE, §1.6). At *fixed gravimetric water content* (the construction-QC case), the same +0.1 g/cm³ moves permittivity by ≈ +0.6 to +1.5 (≈8–10 %), but two-thirds of that signal is the extra water carried by the denser soil, not the solids (INFERENCE, §1.6).

2. **The only well-documented electrical method that solves for BOTH w and ρ_d is the Purdue TDR method** (Siddiqui & Drnevich 1995; Yu & Drnevich 2004; ASTM D6780). It works by measuring two quantities (apparent permittivity K_a and bulk conductivity EC_b) and using *two soil-specific linear calibrations* of the same algebraic form, so that w and ρ_d fall out of a 2×2 solve. Reported accuracy with soil-specific calibration: water content within ≈ ±1 percentage point, dry density within ≈ ±3 % (FACT, JTRP-2003/07 summary). The method's own investigators documented that "small scatter in the predicted moisture content" produces "huge change in the predicted value of the dry density" (FACT, FDOT BC353-30), that pore-fluid conductivity differences between lab calibration and field wreck the EC_b leg (FACT, FDOT BD544-19), and that fat clays attenuate the signal (FACT). The commercial MDI product's field record against nuclear gauges was poor to erratic (dry density differences of 2–25 pcf on aggregate base; FACT, NJDOT 2007).

3. **Independent evaluations of the two commercial impedance gauges (Humboldt EDG, TransTech SDG) consistently find they need site calibration against a reference density and still do not resolve small density changes.** Key numbers: SDG uncorrected R² = 0.17 vs nuclear on 16 fine-grained soils, R² = 0.83–0.87 only after soil-property correction plus a field calibration point, and "unable to distinguish as much change in dry density as did the nuclear gauge" (FACT, ERDC TR-13-20). EDG vs drive cylinder: mean |Δ| 9.86 pcf, SD 6.37 pcf, R² 0.24 (FACT, Nebraska 2011). EDG best case (Vermont, granular): mean Δ 2.48 pcf, SD 1.81 pcf, R² 0.91 (FACT). Delaware EDG RMSE for dry unit weight 0.32–0.62 kN/m³ (≈2.0–3.9 pcf) *using the calibration data set for validation* (FACT, Meehan & Hertz). NCHRP Synthesis 456 survey: most DOTs rated MDI/EDG/SDG accuracy "fair or poor" and none recommended adoption (FACT).

4. **A frequency sweep does not, on present evidence, supply an independent "density axis."** The low-frequency (<10 kHz) polarization signal scales with CEC/specific surface area and surface conductivity, not porosity (FACT, Revil 2017; GJI 2026). The 1 MHz–1 GHz relaxations (bound water, Maxwell-Wagner) scale with water content, clay content, CEC and salinity; the one broadband study that tried to recover porosity notes porosity and solid-phase permittivity "remain correlated parameters difficult to decouple" (FACT, Schmidt et al. 2025 arXiv). The IEEE TGRS 2018 paper claiming "simultaneous determination of water saturation and porosity" from broadband spectra could not be accessed (UNKNOWN as to accuracy; it exists—DOI in sources).

5. **Conclusion for the feasibility study:** dry density is *conditionally identifiable* — identifiable only via soil-specific calibration that fixes the solid-phase permittivity, the surface-conductivity term, and the pore-water conductivity. Without those, a permittivity–conductivity pair (at one or many frequencies) is degenerate among (ρ_d, θ, σ_w, clay/CEC). A $1,500 device can plausibly match SDG/EDG-class performance (±3–6 pcf after a site calibration point) but there is no published physical basis for calibration-free density to ±1–2 pcf.

---

## 1. Dielectric mixing models and how bulk density enters

### 1.1 Topp et al. (1980) — empirical polynomial (no density term)

FACT. θ_v = −5.3×10⁻² + 2.92×10⁻² K_a − 5.5×10⁻⁴ K_a² + 4.3×10⁻⁶ K_a³ ([Campbell Sci. statement of the Topp equation](https://help.campbellsci.com/cs650-cs655/cs650-cs655/operation/topp-equation.htm?TocPath=Operation%7CWater+content+reflectometer+method+for+measuring+volumetric+water+content%7C_____1); original: [Topp, Davis & Annan 1980, WRR 16:574](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/WR016i003p00574)). Campbell notes it overestimates water content for OM > 5 %, clay > 20 %, or porosity > 0.5. A review fetched via [Academia (Ju et al. 2010 context)](https://www.academia.edu/24186756/Measuring_Soil_Water_Content_With_Time_Domain_Reflectometry) states Topp "works well for intermediate bulk density range (1.20–1.40 g cm⁻³)" and "produces large discrepancies at low bulk density values" (FACT).

Implication (INFERENCE): the Topp curve is itself a density-averaged calibration; its known failure at non-typical densities is the first hint that density is "in" the permittivity.

### 1.2 CRIM / Birchak refractive-index model (explicit density)

FACT (as given in the same review, attributed to Roth et al. 1990, WRR 26:2267, [DOI 10.1029/wr026i010p02267](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/wr026i010p02267)):

  ε^α = θ ε_w^α + (1−φ) ε_s^α + (φ−θ) ε_a^α,  with α = 0.5, ε_w = 80.36 (20 °C), ε_a = 1

Rearranged (FACT, same source): θ = [ε^0.5 − (ρ_b/ρ_s)(ε_s^0.5 − 1) − 1]/(ε_w^0.5 − 1) with 1−φ = ρ_b/ρ_s. Roth et al. reported RMSE < 0.020 m³/m³ for most soils, 0.031–0.037 for low-density soils (FACT).

Solid-phase permittivity: Dobson et al. use ε_s = 4.7 (FACT, [ISPRS 2022 restatement](https://isprs-archives.copernicus.org/articles/XLIII-B3-2022/249/2022/isprs-archives-XLIII-B3-2022-249-2022.pdf)); Peplinski/Dobson give ε_s = (1.01 + 0.44 ρ_s)² − 0.062 (≈ 4.7 for ρ_s = 2.66) — this formula is from my knowledge of Dobson 1985 and was **not verified** in a fetched source (UNKNOWN-verification). Exponent α: the Acta Geotechnica 2019 study found α = 0.4–0.8 across five soils from sand to bentonite (FACT, [Springer](https://link.springer.com/article/10.1007/s11440-019-00805-x)).

### 1.3 Dobson (1985) / Peplinski (1995) semi-empirical model

FACT ([ISPRS 2022](https://isprs-archives.copernicus.org/articles/XLIII-B3-2022/249/2022/isprs-archives-XLIII-B3-2022-249-2022.pdf), restating Dobson 1985):

  ε' = [1 + (ρ_b/ρ_s)(ε_s^α − 1) + m_v^β' ε'_fw^α − m_v]^(1/α), α = 0.65
  β' = 1.2748 − 0.519 S − 0.152 C (S, C = sand, clay mass fractions)
  ε_s = 4.7, ρ_s = 2.65 g/cm³; free-water Debye parameters at 20 °C: ε_w0 = 80.15, ε_w∞ = 4.9, 2πτ_w = 5.83×10⁻¹¹ s.

The imaginary-part exponent β'' = 1.33797 − 0.603 S − 0.166 C and Peplinski's effective conductivity σ_eff = 0.0467 + 0.2204 ρ_b − 0.4111 S + 0.6614 C (0.3–1.3 GHz) are from my memory of [Peplinski, Ulaby & Dobson 1995, IEEE TGRS 33:803](https://www.osti.gov/biblio/137130) and its [1995 corrigendum](https://ui.adsabs.harvard.edu/abs/1995ITGRS..33.1340P/abstract); **not verified in a fetched full text** (flag). Note the model embeds bulk density twice: in the solid term and in σ_eff.

Hallikainen et al. 1985 polynomial (FACT, same ISPRS source), 1.4 GHz: ε = a₀ + a₁S + a₂C + (b₀ + b₁S + b₂C)m_v + (c₀ + c₁S + c₂C)m_v², with a₀=2.378, a₁=0.326, a₂=−0.046, b₀=10.750, b₁=59.894, b₂=15.704, c₀=73.555, c₁=−58.372, c₂=−14.154. Note: no density term at all.

### 1.4 Malicki, Plagge & Roth (1996) — explicit bulk density correction

FACT (two independent restatements: [USDA-ARS Tucson resonant-length paper](https://www.tucson.ars.ag.gov/unit/publications/PDFfiles/1272.pdf) and the [Academia review](https://www.academia.edu/24186756/Measuring_Soil_Water_Content_With_Time_Domain_Reflectometry)):

  θ_v = (√ε − 0.819 − 0.168 ρ_b − 0.159 ρ_b²)/(7.17 + 1.18 ρ_b)

The user's version is **verified** (one OCR copy read 0.519 for the ρ² term; the ARS copy and the standard citation give 0.159). The ARS paper gives the practical magnitude: "a TDR unit calibrated in soil with a ρ_b of 1.5 g cm⁻³ will read a θ_v of 0.12 m³ m⁻³" when true θ_v = 0.10 in soil of ρ_b = 1.7 g cm⁻³ (FACT) — i.e., 0.2 g/cm³ of density masquerades as 0.02 m³/m³ of water. The Academia review reports Malicki RMSE 0.042–0.070 m³/m³ in a later field validation (FACT).

INFERENCE from the Malicki equation (my computation): at ε = 12, θ_v = 0.238, 0.217, 0.197, 0.176 for ρ_b = 1.4, 1.6, 1.8, 2.0 g/cm³ — so ∂θ/∂ρ_b ≈ −0.10 m³/m³ per g/cm³, i.e., 0.1 g/cm³ ≈ 0.010 m³/m³ water equivalent — about double the CRIM figure in §1.6 because Malicki's fit implicitly includes bound-water/texture covariance with density.

### 1.5 Ledieu (1986), Jacobsen & Schjønning (1993), Ferré

- Ledieu et al. 1986 (linear in √ε: θ = 0.1138√ε − 0.1758) — from memory; **not verified in fetched text** (UNKNOWN-verification).
- Jacobsen & Schjønning 1993 (J. Hydrol. 151:147) — a third-order polynomial in ε with added ρ_b, clay and OM terms. I found the paper cited many times but could not fetch coefficients (UNKNOWN). Ju et al. 2010 (in the Academia review) offer a modern replacement: θ_v = 0.1228 √K − 0.1322 ρ_b − 0.0152 (R² = 0.98; RMSE 0.018–0.019 m³/m³ in field validation) (FACT). Note the linear density coefficient −0.132 m³/m³ per g/cm³ — same order as Malicki.
- Zhao et al. 2016 ([J. Zhejiang Univ.-Sci. A](https://link.springer.com/article/10.1631/jzus.A1500065)): universal gravimetric equation w = (−1.4637 + √K_a)/(22.1373 − 1.4606√K_a), R² = 0.90, error ±0.05 g/g; a six-constant dry-density-corrected form raises R² to 0.94 and is needed for ρ_d < 1.3 g/cm³; 418 data points, 45 soils (FACT).
- Seyfried et al. (50 MHz Hydra Probe, [USDA test report](https://www.stevenswater.com/resources/documentation/hydraprobe/HydraProbe_USDA_Test.pdf)): mean |Δθ| using Topp = 0.011 (sand) to 0.093 m³/m³ (high-clay Foothill soil); calibration deteriorates when loss tangent > 1.45 (FACT).

### 1.6 How much does ε change per unit dry density? (INFERENCE — my calculation)

Assumptions: CRIM with α = 0.5, ε_s = 5, ε_w = 80, ρ_s = 2.65.

**(a) Fixed volumetric water content θ, +0.1 g/cm³ in ρ_d:**

| θ (m³/m³) | ρ_d (g/cm³) | ε | Δε for +0.1 g/cm³ | % |
|---|---|---|---|---|
| 0.10 | 1.7 | 6.69 | +0.24 | 3.6 |
| 0.20 | 1.7 | 11.44 | +0.32 | 2.8 |
| 0.30 | 1.7 | 17.44 | +0.39 | 2.2 |

Analytically ∂√ε/∂ρ_d = (√ε_s − 1)/ρ_s = 0.466 (g/cm³)⁻¹. Compare ∂√ε/∂θ = √ε_w − 1 = 7.94. **Ratio ≈ 17:1** — a 0.1 g/cm³ density change is mimicked by a 0.0059 m³/m³ water change. At θ = 0.20, ρ_d = 1.7, +0.01 θ gives Δε = +0.54, versus +0.32 for +0.1 g/cm³.

**(b) Fixed gravimetric water content w (θ = w ρ_d), +0.1 g/cm³:**

| w | ρ_d | ε | Δε | % |
|---|---|---|---|---|
| 0.08 | 1.7 | 8.26 | +0.65 | 7.8 |
| 0.12 | 1.7 | 11.65 | +0.99 | 8.5 |
| 0.16 | 1.7 | 15.63 | +1.40 | 9.0 |

Decomposition at w = 0.12: solid term contributes 0.047 to Δ√ε, water term 0.095 — the "density signal" at fixed w is two-thirds *water*.

**(c) The Purdue calibration form** √K_a ρ_w/ρ_d = a + b w with a = 1, b = 8.5 (Florida sands, FACT below) gives K_a = ρ_d²(1 + 8.5w)²; at w = 0.12, ρ_d = 1.8, +0.1 g/cm³ → ΔK_a = +1.5 (FACT-derived). This is consistent with CRIM case (b).

**What this means for a gauge (INFERENCE):** to see density to ±2 pcf (±0.032 g/cm³) at fixed θ, the instrument plus soil model must resolve ε to ≈ ±0.1 (≈1 %) *and* independently know θ to ±0.002 m³/m³. No field soil model is that good; hence the universal need for a second observable (conductivity) and soil-specific calibration.

**Caveat (FACT):** the Acta Geotechnica 2019 study found the dielectric constant "changes from being directly proportional to dry density to inversely proportional at a threshold specific surface area of between 122 and 147 m²/g" (bound-water permittivity 9–37) ([Springer](https://link.springer.com/article/10.1007/s11440-019-00805-x)). So for high-SSA clays the sign of ∂ε/∂ρ_d at fixed water can flip — a fundamental identifiability hazard for a universal model.

---

## 2. The Purdue TDR method — the best precedent

### 2.1 Equations (FACT)

From the NJDOT 2007 MDI assessment ([Humboldt-hosted PDF](https://www.humboldtmfg.com/pdf/edg/Report-MDI_Nuclear_Gauge_Comparison_091607.pdf)), FDOT BD544-19 ([PDF](https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/research/reports/fdot-bd544-19-rpt.pdf)), FDOT BC353-30 ([PDF](https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/research/reports/fdot-bc353-30-rpt.pdf)) and JTRP-2003/07 ([Purdue e-Pubs](https://docs.lib.purdue.edu/cgi/viewcontent.cgi?article=1501&context=jtrp)):

  (1) √K_a · ρ_w/ρ_d = a + b·w   [Siddiqui & Drnevich 1995]
  (2) √EC_b · ρ_w/ρ_d = c + d·w   [Yu & Drnevich 2004]
  (3) √EC_b = f + g·√K_a   [auxiliary, for lab→field conductivity adjustment]

Simultaneous solution ("one-step method", NJDOT statement):
  ρ_d = ρ_w (d√K_a − b√EC_b)/(a d − b c)
  w = (c√K_a − a√EC_b)/(b√EC_b − d√K_a)

(FDOT BD544-19 writes an algebraically equivalent form.) The one-step method was developed under JTRP so that a single in-situ reading yields both w and ρ_d, replacing the original *two-step* method that required an in-situ probe reading plus a second reading on the excavated soil compacted in a mold (FACT, [JTRP-2003/07 abstract](https://docs.lib.purdue.edu/jtrp/30)). ASTM D6780 codifies it (FACT).

INFERENCE on conditioning: the 2×2 system is singular when b/a = d/c (both calibration lines have the same slope/intercept ratio). Identifiability of ρ_d therefore rests entirely on the *difference in how permittivity and conductivity scale with water*, which is soil-specific and salinity-dependent.

### 2.2 Soil constants and their variability (FACT)

- Florida sands (13 samples): a = 0.87–1.08 (mean 0.99), b = 7.73–9.83 (mean 8.53); recommended a = 1.00, b = 8.50; calibration R² = 0.9826 (FDOT BC353-30). Second FDOT study: a = 0.93–1.07, b = 7.73–9.21; c ranged 0.0036–0.0593 (d not tabulated in extract) (FDOT BD544-19).
- Compaction energy had only a "slight" effect on a and b (FDOT BC353-30).
- INDOT glacial till, Indiana #53 aggregate and lime-stabilized soils "each produced distinct constant sets" (JTRP-2003/07).
- The f and g constants "are dependent on soil type, pore fluid conductivity, and water content" (FDOT BD544-19).

### 2.3 Reported accuracy (FACT unless noted)

| Source | Water content | Dry density | Notes |
|---|---|---|---|
| Feng, Lin, Deschamps, Drnevich 1998 ([JTRP-98/04](https://docs.lib.purdue.edu/jtrp/27)) | TDR std error 1.1 % vs oven (nuclear: 1.8 %) | "could not definitively assess density accuracy because true compacted soil density remained unknown" | >150 lab/field tests; 15–20 min/test |
| Drnevich, Yu, Lovell 2003 ([JTRP-2003/07](https://docs.lib.purdue.edu/cgi/viewcontent.cgi?article=1501&context=jtrp)) | "typically within ±1 percentage point" vs oven | "generally within ±3 percent" vs nuclear/sand cone | Beta testing at 6 partners; basis of ASTM D6780 precision statement |
| FDOT BC353-30 | std error 0.9 %, max error 1.9 % | sensitivity: ±0.05 in a → ±0.67 % ρ_d; ±1.0 in b → ±0.24–3.08 % ρ_d | sands only (SP, SW); "no clayey or silty soil" |
| NJDOT 2007 (MDI on DGA/porous aggregate base) | mean Δ −0.8 to +0.9 % | mean Δ 1.98–24.80 pcf (1.3–18.5 %), MDI typically low | 4-in mold calibration unrepresentative of aggregate |
| Vermont AOT 2007 ([Brown](https://vtrans.vermont.gov/sites/aot/files/highway/documents/materialsandresearch/completedprojects/AOT-Non-NuclearCompactionGaugeComparisonStudy-FinalReport.pdf)) M+DI vs nuclear | R² 0.35; mean Δ 0.78 %, SD 0.59 | R² 0.906; mean Δ 7.03 pcf, SD 3.18, consistently low | granular materials, ~40 tests |
| Nebraska 2011 ([Kim & Cho](http://govdocs.nebraska.gov/epubs/R6000/B016.0165-2011.pdf)) | — | MDI "failed during testing" | — |

INFERENCE: ±3 % of a 120-pcf soil is ±3.6 pcf — roughly nuclear-gauge class *when the soil-specific constants are known* — but the independent DOT field results (NJ, VT) show 7–25 pcf biases when the lab calibration does not represent the field material.

### 2.4 Known weaknesses (FACT)

- **Pore-fluid conductivity mismatch:** "When calibration is performed in the laboratory, the pore fluid conductivity measured does not generally correspond to the field condition and as a result, accurate measurements are not obtained" (FDOT BD544-19). The fix was to project field EC_b onto the lab line via eq. (3) — i.e., abandoning EC_b as an independent observable and using K_a alone plus a lab relation.
- **Error amplification:** "small scatter in the predicted moisture content" produces a "huge change in the predicted value of the dry density" (FDOT BC353-30).
- **Clays:** "unsuitable... clays – due to their high electrical conductivity which weakens the TDR signal" (FDOT BD544-19); "attenuation of the electromagnetic wave can be so large that the MDI is unable to detect the second reflection" in high-plasticity clays (Rathje et al. 2006, [CTR 0-4835-1](https://ctr.utexas.edu/wp-content/uploads/pubs/0_4835_1.pdf)); fat clays required insulated probes (JTRP-2003/07).
- **Gradation limit:** ≤30 % retained on No. 4 and max particle ¾ in (Rathje 2006; NJDOT 2007).
- **Temperature:** "within 5 °C of 20 °C temperature effects could be neglected" otherwise linear corrections required (FDOT BD544-19). Jung, Drnevich & Abou Najm 2013, *J. Geotech. Geoenviron. Eng.* 139(5), [DOI 10.1061/(ASCE)GT.1943-5606.0000794](https://ascelibrary.org/doi/10.1061/%28ASCE%29GT.1943-5606.0000794) — paywalled; I could not extract the coefficients (UNKNOWN). Jung's dissertation abstract confirms the work replaced the ASTM D6780-05 EC_b–w relationship and examined compaction energy, temperature, pore-fluid conductivity and probe geometry ([Purdue](https://docs.lib.purdue.edu/dissertations/AAI3507255)) (FACT). Companion paper: [Jung et al. 2013, "New Methodology for Density and Water Content by TDR"](https://ascelibrary.org/doi/10.1061/%28ASCE%29GT.1943-5606.0000783) (not accessed).
- **Practicalities that killed the MDI:** 15+ min per test, spikes bending, template removal in aggregate, equipment freezing (NJDOT 2007); NCHRP survey: calibration "time consuming" (below).

### 2.5 Recent extensions (FACT, abstracts only)
Bhuyan et al. 2017 (TRR 2655, [DOI 10.3141/2655-10](https://journals.sagepub.com/doi/10.3141/2655-10)) relate TDR voltage drop (i.e., attenuation/conductivity) to bulk density and travel time to θ, with lab calibration functions "independent of moisture and density"; no accuracy numbers in the abstract. Xiao et al. 2021 ([Semantic Scholar PDF](https://pdfs.semanticscholar.org/a847/5485caff984c9cfd2af66b865f656e8e343c.pdf)) fit √ε = 6.56(ρ_d/ρ_w) + 1.17 w (R² 0.99) and note "most TDR sensors on the market do not consider the influence of soil dry density."

---

## 3. Electrical conductivity models — where does density rank?

### 3.1 Archie's law (FACT, [Friedman 2005 review, Comput. Electron. Agric. 46:45](https://www.sciencedirect.com/science/article/abs/pii/S0168169904001255); full text via [Academia](https://www.academia.edu/128527477))

  σ_a/σ_w = n^m (saturated; n = porosity), m = 1.2–4.0 overall; clean sands m ≈ 1.3–1.4, loamy soils 1.5–1.8, consolidated sandstones 1.8–2.0, high-porosity artificial media 3.8–4.4.
  Unsaturated: σ_a/σ_w = n^m S^d, m ≈ 1.3–1.8, d (saturation exponent) ≈ 1.5–2.5.

INFERENCE (from these exponents): at fixed θ = nS, σ_a ∝ n^(m−d) θ^d; with m ≈ 1.5, d ≈ 2, σ_a ∝ n^(−0.5)θ² — so *at fixed volumetric water*, compaction (lower n) slightly *increases* σ_a (a 0.1 g/cm³ increase, n 0.36→0.32, gives ≈ +6 %), whereas a 10 % change in θ gives ≈ +21 % and a 10 % change in σ_w gives +10 %. Density is the weakest of the three.

### 3.2 Rhoades dual-pathway model (FACT)

Rhoades, Raats & Prather 1976 form: σ_a = σ_w θ T(θ) + σ_s, T(θ) = aθ + b (coefficients soil-specific) (Friedman 2005). Rhoades et al. 1989 ([USDA-ARS P1037](https://www.ars.usda.gov/arsuserfiles/20361500/pdf_pubs/P1037.pdf)):

  EC_a = (θ_S + θ_WS)² EC_WS EC_S / (θ_S EC_WS + θ_WS EC_S) + (θ_W − θ_WS) EC_W

with θ_S = ρ_b/ρ_s (solid volume fraction), θ_WS = 0.639 θ_W + 0.011 (r² 0.973), EC_S = 0.019 SP − 0.434 (r² 0.993) or EC_S = 0.0247(%clay) − 0.0236 (r² 0.94), EC in dS/m. Bulk density enters only through θ_S in the series-coupled term; the ARS extraction concluded EC_a sensitivity to compaction is second-order relative to θ_W and EC_W (FACT-paraphrase).

### 3.3 Waxman–Smits / surface conductivity (FACT-lite)
Friedman 2005: surface conductivity from adsorbed counterions "dominates in medium- to fine-textured soils at low solution conductivity." Revil et al. 2017 ([WRR 53, DOI 10.1002/2017WR020655](https://agupubs.onlinelibrary.wiley.com/doi/10.1002/2017WR020655); abstract via [DTU Orbit](https://orbit.dtu.dk/en/publications/complex-conductivity-of-soils/)): 72 soils, 0.1 Hz–45 kHz, six NaCl brines 0.031–22 S/m; surface conductivity and normalized chargeability depend linearly on CEC and specific surface area. The in-phase form σ' = σ_w/F + σ_s with F = φ^(−m) (Waxman–Smits type) is from my knowledge of Revil's papers; the exact coefficient values in the 2017 paper were not extractable from the abstract (UNKNOWN).

### 3.4 Temperature (FACT)
Friedman 2005: ≈2 %/°C for free solution; f_T = 1 − 0.020346(T−25) + 0.003822(T−25)². Ma et al. 2011 ([Precision Agric., DOI 10.1007/s11119-009-9156-7](https://link.springer.com/article/10.1007/s11119-009-9156-7)): the Sheets & Hendrickx exponential f_T = 0.4470 + 1.4034 exp(−T/26.815), as corrected by Corwin & Lesch 2005, "performs the best"; the ratio model at 1.9–2.1 %/°C performs well between 3 and 47 °C; some models "were wrongly cited" in the literature.

### 3.5 Friedman's ranking (FACT)
(1) water content and solution conductivity (dominant; "water content dependence is stronger than salinity"); (2) porosity/bulk density ("secondary but significant"); (3) clay/CEC, especially at low salinity; (4) particle shape/orientation; (5) temperature; (6) particle-size distribution breadth; (7) cation composition (SAR).

INFERENCE for the gauge: σ_b alone is at least a three-unknown function (θ, σ_w, σ_s) before density enters. Adding σ_b to ε gives two equations for four-plus unknowns unless σ_w and σ_s are pinned by calibration — which is precisely what the Purdue c,d and f,g constants do.

---

## 4. Frequency dependence — does a sweep add a density axis?

### 4.1 Mechanisms and their frequency bands (FACT)

- **Electrode polarization / contact impedance:** two-electrode SIP data are dominated by current-electrode impedance below ~100 Hz; for high-conductivity (1000 ppm) samples two-electrode data are reliable only above ~10 kHz; four-electrode configurations avoid this but suffer parasitic capacitive coupling errors >100 mrad above ~1 kHz in resistive samples ([GJI 2026, two- vs four-electrode SIP](https://academic.oup.com/gji/article/246/1/ggag177/8678205)).
- **Low-frequency (1 Hz–45 kHz) induced polarization:** Maxwell-Wagner polarization dominates above 1–5 kHz; below that, the Stern-layer polarization gives M_n = λ[ρ_g(1−φ)CEC]^m_S with R = λ/B ≈ 0.10 ± 0.02 relating normalized chargeability to surface conductivity, independent of temperature and saturation ([GJI 2026 "Induced polarization of soils and unconsolidated sediments"](https://academic.oup.com/gji/article/245/1/ggag067/8489652), 400 Dutch samples). Porosity appears only through (1−φ) times CEC — i.e., inseparable from CEC without an independent CEC measurement. Revil 2017: chargeability itself shows no correlation with CEC; *normalized* chargeability does.
- **Bound-water and Maxwell-Wagner relaxations at 1 MHz–1 GHz:** Wagner et al. 2007 ([ISEMA PDF](https://www.uni-weimar.de/~skom8204/ISEMA2007_Wagner_etal_1.pdf)), 1 MHz–20 GHz on ten soils: α (free water) τ ≈ 0.25–5.9 ps; α' (bound water) τ falls from 9.9 to 2.12 ns with wetting; β (Maxwell-Wagner) τ = 51 ± 19 ns with no systematic moisture dependence; relaxation strengths, σ_DC and stretch exponents "depend strongly on moisture content." Bulk density was measured separately, not inferred.
- Kelleners et al. 2005 ([SSSAJ, DOI 10.2136/sssaj2005.0067a](https://acsess.onlinelibrary.wiley.com/doi/10.2136/sssaj2005.0067a); [Academia](https://www.academia.edu/23089926/Frequency_dependence_of_the_complex_permittivity_and_its_impact_on_dielectric_sensor_calibration_in_soils)), 300 kHz–3 GHz: bentonite ε' > 300 at 10 MHz vs ≈ 80 at high frequency; bentonite agrees with Topp only ≥ 500 MHz; quartz sand nondispersive; recommendation to raise sensor frequency above 500 MHz "to benefit from the relatively stable permittivity region." They packed bentonite at 0.936–1.097 g/cm³ and noted density differences degraded the smoothness of ε(θ) — a nuisance, not a signal.
- Chen & Or 2006 (WRR, [DOI 10.1029/2005WR004744](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2005WR004744) and [10.1029/2005wr004590](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2005wr004590)) — paywalled; they model Maxwell-Wagner enhancement of ε' below ~1 GHz as a function of EC, temperature and geometric shape factors (from my knowledge; UNKNOWN as to numbers).
- Hilhorst 2000 ([SSSAJ 64:1922, PDF](https://stevenswater.com/resources/documentation/1922HilHorst.pdf)): at 30 MHz, ε'_b is linear in σ_b when pore-water conductivity is varied; σ_p = ε'_p σ_b/(ε'_b − ε'_σb=0) with offset ε'_σb=0 = 4.1 average (range 1.9–7.6 across soils, e.g., 1.9 Wichmond, 5.8 Munnikenland, 7.4–7.6 glass beads); valid for θ > 0.10 and σ_p ≤ 0.3 S/m. INFERENCE: the offset is essentially the dry-matrix permittivity, which *does* depend on density and mineralogy — but it varies 4× across materials, so it cannot be predicted from density alone.

### 4.2 Any published density/porosity extraction from spectra?

- **Schmidt, Wagner, Mulder, Emmerich, Bore, Bumberger 2025** ([arXiv 2506.20271](https://arxiv.org/html/2506.20271v1)), 1 MHz–5 GHz on clays: relaxation strength 44.7–129.7 for high-CEC bentonite vs 8.9–25.2 for kaolin/illite; ε'' at 1 and 10 MHz correlates with CEC; porosity estimates from their ABC-M model were "well estimated" for most samples "but with notable outliers," and "porosity and solid particle permittivity" remain correlated parameters difficult to decouple (FACT).
- **"A New Broadband Dielectric Model for Simultaneous Determination of Water Saturation and Porosity"** (IEEE TGRS 2018, [IEEE Xplore 8374045](https://ieeexplore.ieee.org/document/8374045/); [ResearchGate](https://www.researchgate.net/publication/325612484_A_New_Broadband_Dielectric_Model_for_Simultaneous_Determination_of_Water_Saturation_and_Porosity)) — exists, but both pages blocked; accuracy and mechanism UNKNOWN. This is the single most relevant paper to the user's question and should be obtained.
- Loewer, Wagner, Igel et al. (2017, broadband attenuation; [Semantic Scholar](https://www.semanticscholar.org/paper/Frequency-dependent-attenuation-analysis-in-soils-Loewer-Igel/44137d708660fe81d0bfd4cc4ab500eedc6ee9ed)) — not accessed (UNKNOWN).

**Assessment (INFERENCE):** Everything measurable in the sweep — σ_DC, bound-water relaxation strength, MW relaxation strength, low-frequency chargeability — scales with water content, CEC/SSA and salinity first; density enters only via (1−φ) multipliers that are confounded with mineral content. There is no published demonstration that a frequency sweep yields density independent of a soil-specific model. The sweep's real value is *diagnostic*: it can flag clay/CEC (via ε'' at 1–10 MHz or phase at <1 kHz) and thereby select the right calibration branch — which is what the SDG's "80+ frequencies, 300 kHz–40 MHz" (FACT, [Idaho RP 210](https://transtechsys.com/pdf/idahoDotEval.pdf)) appears to do, with modest success.

---

## 5. Confounders with numbers

| Confounder | Effect on ε | Effect on σ | Sources |
|---|---|---|---|
| Temperature | Free water −0.37/°C (≈−0.45 %/°C) [my knowledge, unverified]; Seyfried 50 MHz: nearly saturated sand slope consistent with water; high-clay soils ε_r *increases* 4.5–6.5 over 40 °C (θ error 0.04–0.06 m³/m³); oven-dry soils slightly positive | +1.9–2.1 %/°C; Sheets–Hendrickx/Corwin–Lesch f_T = 0.4470 + 1.4034 e^(−T/26.815) | [Seyfried/USDA](https://www.stevenswater.com/resources/documentation/hydraprobe/HydraProbe_USDA_Test.pdf); [Ma 2011](https://link.springer.com/article/10.1007/s11119-009-9156-7); Or & Wraith 1999 WRR 35:371 (not fetched) |
| Pore-water salinity | Raises ε' at <100 MHz via MW polarization and σ/(ωε₀) leakage into apparent ε (Kelleners); Hilhorst: ε'_b linear in σ_b | Directly proportional; Purdue method's f,g constants salinity-dependent | Kelleners 2005; Hilhorst 2000; FDOT BD544-19 |
| Clay mineralogy / CEC | Bentonite ε' > 300 at 10 MHz; relaxation strength 45–130 (bentonite) vs 9–25 (kaolin/illite); ∂ε/∂ρ_d sign reversal above SSA 122–147 m²/g | Surface conductivity EC_s = 0.0247(%clay) − 0.0236 dS/m; M_n ∝ CEC | Kelleners; Schmidt 2025; Acta Geotech 2019; Rhoades 1989; Revil 2017 |
| Organic matter | Topp overestimates θ for OM > 5 % | OM CEC 160 ± 40 meq/100 g (higher than smectite ≈ 100) | Campbell/Topp; GJI 2026 |
| Iron oxides / magnetics | UNKNOWN — search budget exhausted; Xiao 2021 fitted a √μ calibration (0.306 ρ_d/ρ_w + 0.040 w), implying measurable permeability effects in some subgrades | — | [Xiao 2021](https://pdfs.semanticscholar.org/a847/5485caff984c9cfd2af66b865f656e8e343c.pdf) |
| Gravel / large particles | MDI limited to ≤30 % retained No. 4, ≤¾ in; SDG manual: surface must be free of stones, divots, air pockets; NJDOT: 4-in mold unrepresentative of aggregate; Seyfried: coarse soils are the *best* case for Topp | — | Rathje 2006; NJDOT 2007; [SDG manual](https://transtechsys.com/pdf/SDG200Manual.pdf) |
| Surface air voids / roughness | SDG "should not rock"; TR-16-28 CASE readings "misleading" on density; capacitive sensors weight the near-surface (§6) | Contact resistance | SDG manual; [ERDC TR-16-28](https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf) |
| Anisotropy | Friedman: non-spherical particle orientation changes σ_a directionally; compaction aligns platy particles (INFERENCE) | same | Friedman 2005 |
| Hysteresis | Non-unique EC–θ from drying/wetting rate (Eng. Geol. 2018, [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0013795218304836); abstract not accessible) | — | UNKNOWN magnitude |
| Bulk density itself | +0.1 g/cm³ ≈ +2–4 % ε at fixed θ; Malicki: 0.2 g/cm³ ↔ 0.02 m³/m³ | ≈ +6 % σ at fixed θ (Archie, INFERENCE) | §1.6, §3.1 |

Construction-fill pore-water EC ranges: UNKNOWN from this search (Hilhorst's validity limit 0.3 S/m and Rhoades' agricultural framing suggest 0.05–0.5 S/m as typical non-saline range — INFERENCE only).

---

## 6. Electrode–soil contact

FACT:
- Two-electrode measurements carry the current-electrode electrochemical impedance; four-electrode separation removes it for the in-phase (resistive) part, but capacitive coupling and leakage still corrupt phase above ~1 kHz ([GJI 2026](https://academic.oup.com/gji/article/246/1/ggag177/8678205)).
- Interdigital/fringing-field electrodes: "The penetration depth of the fringing quasi-static electric fields above the interdigital electrodes is proportional to the spacing between the centerlines of the sensing and driven fingers and is independent of frequency" ([Mamishev et al. 2004, Proc. IEEE](https://www.academia.edu/5124925/Interdigital_sensors_and_transducers)); "often, there is a strong correlation between surface condition properties and sensor response."
- McIntosh & Casada 2008 fringing-field grain sensor ([USDA PDF](https://www.ars.usda.gov/ARSUserFiles/30200525/392FringingFieldcapacitancesensor.pdf)): 8.1 % capacitance change from compaction at 49.4 psi overburden — a direct demonstration that density is visible to a capacitive sensor, and that it confounds moisture.
- EDG patent US 6,963,205 ([Justia](https://patents.justia.com/patent/6963205)): single frequency 3.0 MHz, four tapered ¼-in × 3-in steel darts spaced 3–12 in; real impedance → wet density, C/R ratio → water; measured volume "controlled by the depth and spacing of the measurement probes."
- TDR probe sensitivity: Knight 1992 (WRR 28:2345, [DOI 10.1029/92WR00747](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/92WR00747)) and Ferré et al. 1996/1998 (WRR, [10.1029/95WR02576](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/95WR02576), [10.1029/98WR02093](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/98WR02093)) are the standard references showing sensitivity concentrated near the rods and the air-gap effect; Rothe et al. 1997 ([10.1029/97WR00677](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/97WR00677)) documented soil-structure disturbance from probe insertion. All paywalled; specific fractions (e.g., percent of sensitivity within one rod diameter) UNKNOWN from this session. Robinson et al. 2003 review ([VZJ 2:444](https://acsess.onlinelibrary.wiley.com/doi/abs/10.2136/vzj2003.4440)) covers this; not accessible.
- SDG manual: surface must be smooth, unit must not rock, no pushing down, ≥3 ft from large metal, ≥10 ft from buried power lines.

INFERENCE: because a compaction gauge's density signal at fixed θ is only 2–4 % of ε, and near-surface loose material/air gaps under a plate change the sensed ε by far more than that, surface-coupled capacitive sensing is intrinsically the least favorable geometry for density; inserted pins trade this for insertion disturbance (Rothe) and contact impedance.

---

## 7. Measurement depth/volume and independent device evaluations

### 7.1 Depth/volume (FACT unless noted)
- Nuclear gauge: direct transmission with source rod to a maximum 12 in; backscatter "material from the surface to a depth of approximately 4 in" ([ERDC TR-16-28](https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf)). Early Cornell nuclear surface gauge (1952): 4-in layer, ≤2 in lateral beyond plate ([CAA report](https://rosap.ntl.bts.gov/view/dot/81445/dot_81445_DS1.pdf)).
- Sand cone (ASTM D1556): hole volume 0.05–0.1 ft³ depending on max particle size — from my knowledge, not fetched (UNKNOWN-verification).
- SDG 200: 10-in sensor plate, "intended primarily for making density measurements on a standard 12 inch lift"; exact depth not stated ([manual](https://transtechsys.com/pdf/SDG200Manual.pdf)); non-contacting concentric ring electrodes, 300 kHz–40 MHz, 80+ frequencies (Idaho RP 210); ERDC TR-11-42 lists NDG/EDG/SDG at "~6-inch depth" ([TR-11-42](https://transtechsys.com/pdf/GetTRDoc.pdf)).
- EDG: dart depth/spacing controlled (patent); 3 MHz.
- Wenner array depth of investigation: Roy & Apparao 1971 ≈ 0.11 L (L = 3a → 0.33a); Edwards 1977 median depth ≈ 0.17 L (≈ 0.52a) — values from my knowledge of [Edwards 1977, Geophysics 42:1020](https://library.seg.org/doi/10.1190/1.1440762) and [Oldenburg & Li 1999](https://library.seg.org/doi/10.1190/1.1444545); the IRIS note I fetched gives only "0.1–0.3 × AB" for VES ([IRIS](https://www.iris-instruments.com/Pdf_file/Resistivity_Imaging/methods_depth_investigation.pdf)) (FACT). A 2023 Wenner routine paper: spacing a < h/2 keeps measurement within the upper layer ([Springer](https://link.springer.com/article/10.1007/s42452-023-05332-9)) (FACT).
- Fringing-field capacitive: depth ∝ electrode pitch (Mamishev). INFERENCE: to sense a 6-in lift with a surface array needs electrode spacings of order 6–12 in, hence a ~10-in plate, matching the SDG.

### 7.2 Independent evaluations — quantitative table (FACT)

| Study | Device(s) | Soils / n | Dry density result | Moisture result | Verdict |
|---|---|---|---|---|---|
| [ERDC TR-11-42 (Berney et al. 2012)](https://transtechsys.com/pdf/GetTRDoc.pdf) | SDG, EDG, NDG + 7 moisture methods | 7 soils (CH, ML, SP, SP-SC, SM, GP-GM) | not in this report (companion) | TAE: NDG 0.196, SDG(corrected) 0.278, EDG 0.316, oven 0.089; SDG slope 0.979, SD 0.253; EDG slope 1.010, SD 0.318 | SDG "best field device... highly dependent upon calibration" with one field point; EDG needs 3×3 calibration matrix |
| [Berney & Kyzar 2012, TRR 2310](https://journals.sagepub.com/doi/10.3141/2310-03) | SDG, EDG, others | same program | SDG lowest deviations from NDG among SDG/EDG/sand cone/steel shot (via Idaho RP 210) | — | "SDG + frying pan" best NDG alternative |
| [ERDC TR-13-20 (Mejías-Santiago et al. 2013)](https://apps.dtic.mil/sti/tr/pdf/ADA581212.pdf) | SDG 200 vs Troxler 3430 | 16 fine-grained soils, 539 readings, 3 moistures × 3 compaction levels | R² 0.17 uncorrected; 0.83 with soil-property correction (banding within soil types); 0.87 with field calibration point; "unable to distinguish as much change in dry density as did the nuclear gauge from one moisture condition to the next" | — | recommended only for military contingency |
| [ERDC TR-16-28 (2016)](https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf) | TransTech CASE (impedance), Troxler eGauge (low-activity nuclear) | 6 soils (CH, CL, SC×3, GW-GC) | CASE post-calibration R² 0.59 wet / 0.84 dry all soils, per-soil avg R² 0.35–0.38; eGauge R² 0.94; "this same frequency band has difficulty picking up subtle changes in soil density"; "not a functional tool for determining changes in density during the compaction process" | CASE R² 0.98 (calibrated) | CASE "should not be considered a viable soil device" |
| [Meehan & Hertz 2013 (Delaware, EDG)](https://www.academia.edu/55142922/Using_a_Complex_Impedance_Measuring_Instrument_to_Determine_In_Situ_Soil_Unit_Weight_and_Moisture_Content) | EDG vs NDG/drive cyl. | SM/SC; 20 + 29 field pairs, 12 mold pts, 42 box tests | field-calibration RMSE dry unit wt 0.32–0.49 kN/m³ (≈2.0–3.1 pcf) but R² of the impedance–density relation only 0.03–0.36 (Dover) / 0.12–0.15 (Middletown); mold calibration RMSE 0.57–0.62 kN/m³ (3.6–3.9 pcf) | RMSE 0.64–1.26 % | neither calibration gave "strong agreement"; assessment "limited by using calibration dataset for validation"; EDG "more sensitive than NDG to variations in soil borrow source" |
| [Vermont AOT (Brown 2007)](https://vtrans.vermont.gov/sites/aot/files/highway/documents/materialsandresearch/completedprojects/AOT-Non-NuclearCompactionGaugeComparisonStudy-FinalReport.pdf) | EDG, M+DI vs NDG | granular; ~40 tests | EDG R² 0.906, mean Δ 2.48 pcf, SD 1.81; M+DI R² 0.906, mean Δ 7.03, SD 3.18 | EDG R² 0.29, Δ 0.56 %; M+DI R² 0.35 | exploratory; calibration lengthy and needs nuclear gauge |
| [Nebraska (Kim & Cho 2011)](http://govdocs.nebraska.gov/epubs/R6000/B016.0165-2011.pdf) | EDG, MDI, LWD vs drive cyl. | — | NDG mean |Δ| 1.71 pcf, SD 2.49, R² 0.48; EDG 9.86 pcf, SD 6.37, R² 0.24; MDI failed | NDG R² 0.77; EDG 0.48 | nuclear superior |
| [Rathje et al. 2006 (Texas CTR 0-4835-1)](https://ctr.utexas.edu/wp-content/uploads/pubs/0_4835_1.pdf) | EDG, MDI, SQI, PSPA, DCP, Clegg, PANDA | — | qualitative in extract | — | "none of the devices tested is feasible to replace the nuclear gauge"; electrical devices "showed the most promise" |
| [NJDOT 2007 (Jackson)](https://www.humboldtmfg.com/pdf/edg/Report-MDI_Nuclear_Gauge_Comparison_091607.pdf) | MDI vs NDG | DGA & porous aggregate base, 5 sites | mean Δ 1.98–24.80 pcf (1.3–18.5 %) | −0.8 to +0.9 % | unreliable for DGA |
| [Idaho RP 210 / Rose, Wen, Sharma 2014](https://transtechsys.com/pdf/idahoDotEval.pdf); [TRID](https://trid.trb.org/view/1289345) | EDG, SDG vs NDG | 19 project sites | uncorrected SDG poor; both "good estimation" only with project-specific correction factors; "increased scatter" per project | — | "can not provide precise measurements... for QC/QA" |
| [NCHRP Synthesis 456 (Nazzal 2014)](https://www.insitutek.com/wp-content/uploads/2022/06/Non-Nuclear-Methods-for-Compaction-Control-of-Unbound-Materials-NCHRP-20-05Topic-44-10-Synthesis-456-Nazzal-2014.pdf) | survey | 12 DOTs evaluated EDG, 6 MDI, 5 SDG | accuracy/repeatability "fair or poor" | — | "consensus... of not recommending the use of any of the available non-nuclear density devices" |

Not obtained: Sebesta et al. TTI 2006 (soils), Cho et al. JTRP 2011 Indiana, Von Quintus FDOT, MnDOT, Vennapusa & White (Iowa State) SDG studies — UNKNOWN (search budget). Berney & Mejías-Santiago 2017 TRR 2657 ([DOI 10.3141/2657-04](https://journals.sagepub.com/doi/10.3141/2657-04)) compares impedance vs hybrid-nuclear; not accessed.

---

## 8. Identifiability and the moisture–density degeneracy

FACT statements of the degeneracy:
- "the increased density of soil particles in higher ρ_b soil is mistaken for higher θ_v" ([USDA-ARS Tucson](https://www.tucson.ars.ag.gov/unit/publications/PDFfiles/1272.pdf), citing Malicki).
- Fringing-field sensor: compaction alone produced 8.1 % capacitance change, requiring "density compensation for accurate moisture determination" (McIntosh & Casada 2008).
- Purdue method: dry density is obtained *only* because a second, differently-scaling observable (EC_b) is added and both scalings are pre-calibrated; and even then w-scatter is amplified into ρ_d error (FDOT BC353-30) and the EC_b leg is salinity-fragile (FDOT BD544-19).
- SDG/CASE: "difficulty picking up subtle changes in soil density" (TR-16-28); "unable to distinguish as much change in dry density as did the nuclear gauge" (TR-13-20); SDG requires Proctor, gradation and Atterberg inputs and a wet-density offset from a reference device (SDG manual).
- Sign reversal of ∂ε/∂ρ_d in high-SSA soils (Acta Geotech 2019) means even the *direction* of the density effect is soil-dependent.

INFERENCE — formal statement. Observables at frequency f: ε'(f), σ'(f) (or ε''). Unknowns: θ (or w, ρ_d), ρ_d, σ_w, σ_s/CEC, ε_s, T. Mixing models give:
  √ε ≈ (ρ_d/ρ_s)(√ε_s − 1) + θ(√ε_w − 1) + 1 + MW/bound-water terms(θ, σ_w, CEC, f)
  σ ≈ σ_w θ T(θ, ρ_d) + σ_s(CEC, ρ_d)
Density appears with coefficient (√ε_s − 1)/ρ_s ≈ 0.47 per g/cm³ in the first and via T(θ) and (1−φ) in the second — both small and both multiplied by soil-specific constants (ε_s varies 4–9 across minerals; σ_s varies 100× with clay). A frequency sweep adds relaxation strengths and times whose leading dependencies are θ, CEC and σ_w. Hence the Jacobian ∂(observables)/∂(ρ_d) is small and nearly collinear with ∂/∂θ and ∂/∂ε_s, unless ε_s, σ_w and CEC are fixed by calibration. Identifiability is therefore *conditional on calibration*, not fundamental — exactly matching what every field evaluation found.

Best-case precision under calibration (INFERENCE from FACTS): the Purdue ±3 % ρ_d claim and Meehan & Hertz's 2–4 pcf RMSE (in-sample) represent the ceiling demonstrated in literature for an electrical method with a site/soil calibration; 6–10 pcf mean errors (Nebraska, NJDOT, uncorrected SDG) represent the floor without one.

---

## 9. Honest gaps

- Could not obtain: Yu & Drnevich 2004 full text (typical c, d values and their spread); Jung et al. 2013 temperature-correction coefficients; Jacobsen & Schjønning 1993 coefficients; Ledieu 1986 verification; Peplinski σ_eff verification; Or & Wraith 1999; Chen & Or 2006 numbers; Weller/Slater SIP surface-area relations; the IEEE TGRS 2018 saturation+porosity paper; Sebesta 2006, Cho 2011, Von Quintus, MnDOT, Vennapusa/White; Ferré/Knight sensitivity fractions; ASTM D6780 and D7830 precision statements; construction-fill pore-water EC ranges; iron-oxide/magnetic effects; aggregate permittivities.
- The Dobson/Peplinski coefficient set above should be re-verified against the IEEE originals before use in design.
- All "per 0.1 g/cm³" sensitivities in §1.6 are model calculations, not measurements; the Acta Geotechnica 2019 result shows the model can be qualitatively wrong for high-SSA clays.

---

## Sources

Dielectric models
- Topp, Davis & Annan 1980, WRR 16:574 — https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/WR016i003p00574 ; equation as stated by Campbell Sci. — https://help.campbellsci.com/cs650-cs655/cs650-cs655/operation/topp-equation.htm?TocPath=Operation%7CWater+content+reflectometer+method+for+measuring+volumetric+water+content%7C_____1
- Roth et al. 1990, WRR 26:2267 — https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/wr026i010p02267
- Review with Topp/Roth/Malicki/Ju equations — https://www.academia.edu/24186756/Measuring_Soil_Water_Content_With_Time_Domain_Reflectometry
- Malicki equation and density-misread example (USDA-ARS Tucson) — https://www.tucson.ars.ag.gov/unit/publications/PDFfiles/1272.pdf
- Dobson/Hallikainen coefficients (ISPRS 2022) — https://isprs-archives.copernicus.org/articles/XLIII-B3-2022/249/2022/isprs-archives-XLIII-B3-2022-249-2022.pdf
- Peplinski, Ulaby & Dobson 1995, IEEE TGRS 33:803 — https://www.osti.gov/biblio/137130 ; corrections — https://ui.adsabs.harvard.edu/abs/1995ITGRS..33.1340P/abstract
- Zhao et al. 2016, J. Zhejiang Univ.-Sci. A — https://link.springer.com/article/10.1631/jzus.A1500065
- Seyfried et al., 50 MHz Hydra Probe USDA test — https://www.stevenswater.com/resources/documentation/hydraprobe/HydraProbe_USDA_Test.pdf
- Dry density effects vs SSA, Acta Geotechnica 2019 — https://link.springer.com/article/10.1007/s11440-019-00805-x
- Soil-specific calibration errors, GI 2023 — https://gi.copernicus.org/articles/12/45/2023/
- Pan et al. 2021 VZJ porosity variation — https://acsess.onlinelibrary.wiley.com/doi/10.1002/vzj2.20096

Purdue TDR
- Feng, Lin, Deschamps, Drnevich 1998 JTRP-98/04 — https://docs.lib.purdue.edu/jtrp/27
- Drnevich, Yu, Lovell 2003 JTRP-2003/07 — https://docs.lib.purdue.edu/jtrp/30 ; PDF — https://docs.lib.purdue.edu/cgi/viewcontent.cgi?article=1501&context=jtrp
- Yu & Drnevich 2004 JGGE 130:922 — https://ascelibrary.org/doi/10.1061/(ASCE)1090-0241(2004)130:9(922)
- FDOT BC353-30 — https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/research/reports/fdot-bc353-30-rpt.pdf
- FDOT BD544-19 — https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/research/reports/fdot-bd544-19-rpt.pdf
- NJDOT 2007 MDI assessment — https://www.humboldtmfg.com/pdf/edg/Report-MDI_Nuclear_Gauge_Comparison_091607.pdf
- Jung, Drnevich, Abou Najm 2013 temperature corrections — https://ascelibrary.org/doi/10.1061/%28ASCE%29GT.1943-5606.0000794 ; new methodology — https://ascelibrary.org/doi/10.1061/%28ASCE%29GT.1943-5606.0000783 ; Jung dissertation — https://docs.lib.purdue.edu/dissertations/AAI3507255
- Bhuyan et al. 2017 TRR 2655 — https://journals.sagepub.com/doi/10.3141/2655-10 ; CGJ 2018 — https://cdnsciencepub.com/doi/10.1139/cgj-2017-0618
- Xiao et al. 2021 — https://pdfs.semanticscholar.org/a847/5485caff984c9cfd2af66b865f656e8e343c.pdf
- Extending TDR capability 2018 JGGE — https://ascelibrary.org/doi/10.1061/%28ASCE%29GT.1943-5606.0001792

Electrical conductivity
- Friedman 2005, Comput. Electron. Agric. 46:45 — https://www.sciencedirect.com/science/article/abs/pii/S0168169904001255 ; full text — https://www.academia.edu/128527477
- Rhoades et al. 1989, SSSAJ (USDA-ARS P1037) — https://www.ars.usda.gov/arsuserfiles/20361500/pdf_pubs/P1037.pdf
- Ma et al. 2011, Precision Agric. — https://link.springer.com/article/10.1007/s11119-009-9156-7
- Revil et al. 2017, WRR 53 "Complex conductivity of soils" — https://agupubs.onlinelibrary.wiley.com/doi/10.1002/2017WR020655 ; abstract — https://orbit.dtu.dk/en/publications/complex-conductivity-of-soils/
- Revil 2013 WRR effective conductivity/permittivity 1 mHz–1 GHz — https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2012WR012700
- Non-unique EC–θ hysteresis, Eng. Geol. 2018 — https://www.sciencedirect.com/science/article/abs/pii/S0013795218304836

Frequency dependence / SIP
- Kelleners et al. 2005 SSSAJ — https://acsess.onlinelibrary.wiley.com/doi/10.2136/sssaj2005.0067a ; full text — https://www.academia.edu/23089926/Frequency_dependence_of_the_complex_permittivity_and_its_impact_on_dielectric_sensor_calibration_in_soils
- Hilhorst 2000 SSSAJ 64:1922 — https://stevenswater.com/resources/documentation/1922HilHorst.pdf
- Wagner et al. 2007 ISEMA — https://www.uni-weimar.de/~skom8204/ISEMA2007_Wagner_etal_1.pdf
- Schmidt, Wagner et al. 2025 arXiv — https://arxiv.org/html/2506.20271v1
- IEEE TGRS 2018 broadband saturation+porosity — https://ieeexplore.ieee.org/document/8374045/
- Chen & Or 2006 WRR — https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2005WR004744 ; https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2005wr004590
- GJI 2026 "Induced polarization of soils and unconsolidated sediments" — https://academic.oup.com/gji/article/245/1/ggag067/8489652
- GJI 2026 two- vs four-electrode SIP — https://academic.oup.com/gji/article/246/1/ggag177/8678205
- Loewer et al. attenuation analysis — https://www.semanticscholar.org/paper/Frequency-dependent-attenuation-analysis-in-soils-Loewer-Igel/44137d708660fe81d0bfd4cc4ab500eedc6ee9ed

Electrode contact / sample volume
- Mamishev et al. 2004 Proc. IEEE — https://www.academia.edu/5124925/Interdigital_sensors_and_transducers
- McIntosh & Casada 2008 IEEE Sensors J. — https://www.ars.usda.gov/ARSUserFiles/30200525/392FringingFieldcapacitancesensor.pdf
- Knight 1992 WRR — https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/92WR00747
- Ferré et al. 1996, 1998 WRR — https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/95WR02576 ; https://agupubs.onlinelibrary.wiley.com/doi/10.1029/98WR02093
- Rothe et al. 1997 WRR — https://agupubs.onlinelibrary.wiley.com/doi/10.1029/97WR00677
- Robinson et al. 2003 VZJ review — https://acsess.onlinelibrary.wiley.com/doi/abs/10.2136/vzj2003.4440
- EDG patent US 6,963,205 — https://patents.justia.com/patent/6963205
- Wenner depth: Edwards 1977 — https://library.seg.org/doi/10.1190/1.1440762 ; Oldenburg & Li 1999 — https://library.seg.org/doi/10.1190/1.1444545 ; IRIS note — https://www.iris-instruments.com/Pdf_file/Resistivity_Imaging/methods_depth_investigation.pdf ; Wenner routine 2023 — https://link.springer.com/article/10.1007/s42452-023-05332-9

Device evaluations
- ERDC/GSL TR-11-42 — https://transtechsys.com/pdf/GetTRDoc.pdf
- Berney & Kyzar 2012 TRR 2310 — https://journals.sagepub.com/doi/10.3141/2310-03
- ERDC/GSL TR-13-20 (SDG fine-grained) — https://apps.dtic.mil/sti/tr/pdf/ADA581212.pdf
- ERDC/GSL TR-16-28 — https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf
- Berney & Mejías-Santiago 2017 TRR 2657 — https://journals.sagepub.com/doi/10.3141/2657-04
- Meehan & Hertz 2013 — https://www.academia.edu/55142922/Using_a_Complex_Impedance_Measuring_Instrument_to_Determine_In_Situ_Soil_Unit_Weight_and_Moisture_Content ; https://udspace.udel.edu/handle/19716/12789
- Vermont AOT (Brown 2007) — https://vtrans.vermont.gov/sites/aot/files/highway/documents/materialsandresearch/completedprojects/AOT-Non-NuclearCompactionGaugeComparisonStudy-FinalReport.pdf
- Nebraska DOR 2011 (Kim & Cho) — http://govdocs.nebraska.gov/epubs/R6000/B016.0165-2011.pdf
- Rathje et al. 2006 CTR 0-4835-1 — https://ctr.utexas.edu/wp-content/uploads/pubs/0_4835_1.pdf
- Idaho RP 210 — https://transtechsys.com/pdf/idahoDotEval.pdf ; Rose, Wen & Sharma 2014 TRID — https://trid.trb.org/view/1289345
- NCHRP Synthesis 456 (Nazzal 2014) — https://www.insitutek.com/wp-content/uploads/2022/06/Non-Nuclear-Methods-for-Compaction-Control-of-Unbound-Materials-NCHRP-20-05Topic-44-10-Synthesis-456-Nazzal-2014.pdf ; NAP — https://www.nationalacademies.org/publications/22431
- SDG 200 Operator's Handbook — https://transtechsys.com/pdf/SDG200Manual.pdf ; product page — https://transtechsys.com/products/sdg200
- ASTM D7830 — https://www.astm.org/d7830_d7830m-13.html
- CAA 1952 nuclear surface gauge (historical depth data) — https://rosap.ntl.bts.gov/view/dot/81445/dot_81445_DS1.pdfagentId: a781da529ea93623d (use SendMessage with to: 'a781da529ea93623d', summary: '<5-10 word recap>' to continue this agent)
<usage>subagent_tokens: 184458
tool_uses: 129
duration_ms: 1065233</usage>