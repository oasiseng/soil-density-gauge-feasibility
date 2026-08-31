# R1 — ASTM Standards Landscape for Non-Nuclear Soil Density/Moisture QC (research memo)

*Research memo compiled 2026-08-31 by a research subagent for the Fable feasibility study. Labels: FACT (sourced, URL given) · INFERENCE (reasoning from sourced facts) · UNKNOWN (could not verify; usually paywalled standard text). Access caveat: ASTM store pages expose only scope/significance text. Full text of D7830 was recovered from third-party mirrors of the 2013 and 2014(2021)e1 editions; the 2025 edition text itself was not accessible.*

---

## 1. ASTM D7830/D7830M — Electromagnetic Soil Density Gauge

### 1.1 Identity and editions
- FACT: Title: "Standard Test Method for In-Place Density (Unit Weight) and Water Content of Soil Using an Electromagnetic Soil Density Gauge." Current edition D7830/D7830M-25, "Active, Last Updated: March 4, 2025," 18 pages, $80, Committee D18 / Subcommittee D18.08, DOI 10.1520/D7830_D7830M-25. https://store.astm.org/d7830_d7830m-25.html
- FACT: Edition history: D7830-13 (original, 2013), D7830-14 (17 pp), D7830-14(2021)e1 (reapproval + editorial), D7830-25. https://store.astm.org/d7830_d7830m-14.html ; https://webstore.ansi.org/standards/astm/astmd7830d7830m142021e1 ; https://webstore.ansi.org/standards/astm/astmd7830d7830m25red
- FACT: ASTM's 2013 announcement: developed by D18.08 "Special and Construction Control Tests"; technical contact Ronald Berube, engineering manager at QCQA Labs. Positioned as an alternative to D1556, D6780, D6938. https://www.astm.org/news/place-determination-density-and-water-content-mj13
- FACT: Work item WK68316 (initiated 2019) exists only to establish a technical contact. https://www.astm.org/membership-participation/technical-committees/workitems/workitem-wk68316
- UNKNOWN: What changed in the 2025 revision. Page count rose from 17 to 18. The -25 Significance & Use says the method is "useful for quality control **and acceptance** of compacted soil" (store page), whereas the 2013 scope said "in-process quality control ... Site or material characterization is not an intended result."

### 1.2 Scope
- FACT (2013 text, §1.1): "determining in-place properties of non-frozen, unbound soil and soil aggregate mixtures such as total density, gravimetric water content and relative compaction by measuring the electromagnetic impedance of the compacted soil." §1.1.1: "intended for in-process quality control of earthwork projects." https://pdfcoffee.com/astm-d7830-d7830m-2013-8750-pdf-free.html
- FACT (2014 onward): wording changed to "intrinsic impedance." Applies to "naturally occurring fine- or coarse-grained soils and composites/mixtures."

### 1.3 Principle, apparatus, geometry, depth
- FACT (2013 §4): "The total or wet density and water content ... are correlated to empirical data using an electromagnetic impedance spectroscopy device"; "The measurement spectrum is made up of frequencies ranging from 30 kHz to 50 MHz."
- FACT (2013 §6.10): "circular sensor 280 mm [11 in.] in diameter, the typical maximum measured volume is approximately 0.0034 m³ [0.12 ft³]." Fig. 2 shows "Transmit Electrode / Sense Electrode".
- INFERENCE: 0.0034 m³ under a 280 mm circle corresponds to an effective depth of ~55 mm (~2.2 in.) if cylindrical. Far shallower than the 150–300 mm direct-transmission nuclear measurement and shallower than a typical 200–300 mm lift.
- FACT (2013 §7): apparatus = electronic circuitry, rugged housing, and an "Infrared Temperature Measuring Device ... ±0.5°C."
- INFERENCE: The 280 mm circular plate and 30 kHz–50 MHz match the TransTech SDG 200, not the Humboldt EDG (four steel darts, single 3.0 MHz). Humboldt's EDGe cites AASHTO T 399 (formerly TP 112, "Complex Impedance Methodology," 10 kHz–40 MHz). So D7830 ≈ SDG-type plate gauge; AASHTO T 399 / ASTM D7698 ≈ EDG-type. https://transtechsys.com/pdf/sdg200brochure.pdf ; https://patents.justia.com/patent/6963205 ; https://store.accuristech.com/standards/aashto-t-399-22?product_id=2568724

### 1.4 Calibration / "soil model" / companion tests
- FACT (2014(2021)e1 §8): The gauge associates the soil with "the correct predetermined soil model." Information required "may include but not limited to": maximum dry density and optimum water content (D698/D1557), percent >75 mm and 75–19 mm, Cu and Cc (D422), PL and LL (D4318). https://www.studocu.com/en-us/document/ca-advancing-pathways-for-students-in-los-angeles-co/international-scm/astm-d7830d7830m-142021e1-standard-test-method-for-soil-density-measurement/137899513
- FACT (§8): "Prior to using the gauge derived water content on any new material, the value should be verified by comparison to another accepted test method," likewise density. Reference methods: density — D1556, D2167, D2937, D6938; water — D2216, D4643, D4944, D4959. Companion-test minimum: "at least three sets of test results taken in an area of a compaction project where material has been placed at different water contents."
- INFERENCE: The standard does not prescribe the mathematical model; proprietary algorithms are implicitly permitted. The three companion sets are a verification/offset requirement with no stated statistical acceptance criterion (UNKNOWN whether -25 adds one).
- FACT (SDG 200 handbook): requires Proctor, gradation, Atterberg inputs; recommends 3–5 companion locations; "This average difference will be your offset"; five-point cloverleaf averaged per test. https://www.atlanticsupply.com/wp-content/uploads/SDG200Manual.pdf
- FACT (Humboldt EDG, per Delaware study): manufacturer recommended "6 field test points at three different moisture contents and two levels of compaction." https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/1/1139/files/2013/10/Rpt.-220-Using-Electrical-Density-Gauges-for-Field-Comaction-Control-29hpoue.pdf
- FACT (AASHTO T 399-22): claims lab calibration "for field use without requiring additional field calibration."

### 1.5 Interferences and limits
- FACT (2013 §6): soil temperature 10–40 °C; problem materials: metal, organics, high iron, volcanic rock, cemented particles, recycled/asphalt/cement/lime/fly ash, elevated pore-water conductivity; degraded performance when "significantly drier/wetter than optimum," "compaction below 80% maximum dry density," large air voids, proximity to high-tension lines; oversize → D4718.

### 1.6 Precision and bias
- FACT (2014(2021)e1 §12): precision defined via ≥20 repetitive measurements picking up and replacing the gauge. Table 2 (four operators, six locations; kg/m³):

| USCS | Wet density (mean ± SD) | Vol. water (mean ± SD) | Dry density (mean ± SD) | w (%) |
|---|---|---|---|---|
| SP | 2052 ± 84; 2185 ± 104 | 127 ± 22; 159 ± 24 | 1925 ± 62; 2026 ± 80 | 6 ± 1; 7 ± 0 |
| CL | 2041 ± 9; 2235 ± 14 | 373 ± 3; 146 ± 8 | 1669 ± 6; 2089 ± 8 | 22 ± 0; 7 ± 0 |
| Silty sand/gravel | 1863 ± 30; 1869 ± 64 | 86 ± 6; 184 ± 16 | 1776 ± 24; 1685 ± 48 | 4 ± 0; 10 ± 0 |

Bias: "a statement of ... bias cannot be made."
- INFERENCE: These are repeatability values. The SP dry-density SD of 62–80 kg/m³ (3.9–5.0 pcf) is an order of magnitude worse than D6938's 4–7 kg/m³ and comparable to the full width of a typical acceptance band. Extraction fidelity of the mirrored text is imperfect — treat cells as approximate.

### 1.7 Independent evaluations of D7830-type devices (quantitative)
- **NCHRP Synthesis 456 (Nazzal 2014)**: 41 of 51 agencies responded; 29 had not evaluated any non-nuclear density device; EDG most evaluated (12), MDI 6, SDG 5. "Most DOTs ... found the accuracy and repeatability of those devices to be fair or poor." Consensus not to recommend. https://www.insitutek.com/wp-content/uploads/2022/06/Non-Nuclear-Methods-for-Compaction-Control-of-Unbound-Materials-NCHRP-20-05Topic-44-10-Synthesis-456-Nazzal-2014.pdf
- **Idaho RP 210 (2015)**: 21 sites; EDG, SDG 200, GeoGauge. "The team does not recommend the use of any of the NNDGs tested for unbound materials." https://transtechsys.com/pdf/idahoDotEval.pdf
- **Nebraska DOR (2011)**, vs drive cylinder: NDG R² 0.483, avg diff 1.71 pcf, SD 2.49 pcf, pass/fail agreement 72.8%; **EDG R² 0.241, avg diff 9.86 pcf, SD 6.37 pcf, pass/fail agreement 39.8%.** Recommended site-specific soil models with "minimum 9 laboratory tests (vs. recommended 3)." MDI malfunctioned. http://govdocs.nebraska.gov/epubs/R6000/B016.0165-2011.pdf
- **Delaware (Meehan & Hertz 2011)**: EDG dry density vs NDG RMSE 0.427–0.485 kN/m³ (2.7–3.1 pcf); moisture RMSE 1.26–1.36%. Large-box: 1.8–2.7 pcf, 0.72–1.02%. Mold-based calibration R² 0.96–0.97 (density).
- **ERDC (SDG 200, 16 fine-grained soils, ADA581212)**: uncorrected SDG vs NDG R² = 0.17; with statistical correction 0.83; + one calibration point 0.87. Plastic limit r = 0.81 and PI r = 0.68 as predictors of SDG error. "Significant banding within a known soil type" — the gauge read all points on a soil as the same density. Recommendation: calibrate dry density with "at least one independent density sample." https://apps.dtic.mil/sti/tr/pdf/ADA581212.pdf
- **ERDC/GSL TR-11-42 (2012), moisture**: total analytical error — lab oven 0.089; NDG 0.196; SDG (offset-corrected) 0.278; EDG 0.316 ("worst precision of all devices tested"). https://transtechsys.com/pdf/GetTRDoc.pdf
- **TxDOT 0-4835-1 (2006)**: "none of the devices tested is feasible to replace the nuclear gauge." https://ctr.utexas.edu/wp-content/uploads/pubs/0_4835_1.pdf
- **Louisiana LTRC FR 600 (2018)**: eGauge (low-activity nuclear) dry density R² 0.84, moisture R² 0.67 vs NDG. https://www.ltrc.la.gov/pdf/2018/FR_600.pdf
- **ERDC/GSL TR-16-28 (2016)**: eGauge vs NDG R² 0.94; TransTech CASE wet density R² 0.59, per-soil 0.35. https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf
- **Kentucky KTC (2021)**: 82.5% of eGauge/NDG density pairs within ±5%; only 48.0% of eGauge moisture readings within ±5 points of lab vs 88.2% for NDG. https://rosap.ntl.bts.gov/view/dot/64617
- **Troxler/IRF 2016**: "no such non-nuclear solution has been found." https://www.troxlerlabs.com/wp-content/uploads/2023/07/IRF2016-Pages-445-456-Dep.pdf

## 2. ASTM D1556/D1556M — Sand-Cone
- FACT: D1556/D1556M-24. Soils without appreciable coarse material >1½ in; not suitable for organic, saturated, or highly plastic soils. https://store.astm.org/d1556_d1556m-24.html
- FACT: minimum hole volumes 1415 cm³ (½ in max particle), 2125 cm³ (1 in), 2830 cm³ (1½ in). Precision: "Test data on precision is not presented ... not feasible or too costly." https://gosco.vn/wp-content/uploads/2025/02/astm_d1556.pdf
- FACT: Idaho found sand-cone results "highly variable and inconsistent."

## 3. ASTM D6938 — Nuclear
- FACT: D6938-23. Direct transmission "up to 300 mm (12 in.)"; backscatter. "Rapid, nondestructive technique ... used for quality control and acceptance testing." https://store.astm.org/d6938-23.html
- FACT: Backscatter — "Approximately 50% of the typical measurement results from the ... upper 50 to 75 mm"; direct-transmission volume ≈0.0057 m³ (0.20 ft³) at 150 mm. Calibration verified ≤12 months; daily standardization against reference block (tolerance ratios 0.99–1.01 density, 0.98–1.02 moisture). "Prior to using the gauge-derived water content on any new material, the value should be verified by comparison to another ASTM method such as D2216, D4643, D4944, or D4959." No soil-specific density calibration is required. Test time: ~2 min per Purdue JTRP 1998 comparison (vs 15–20 min TDR). https://pdfcoffee.com/astm-d6938-15-nuclear-densitometerpdf-pdf-free.html ; https://docs.lib.purdue.edu/jtrp/27
- FACT (precision, 8 gauges): direct-transmission wet-density repeatability SD 7.4 kg/m³ (0.46 pcf) ML, 5.4 (0.34) CL, 4.2 (0.26) SP; backscatter ML 16.0 kg/m³ (1.00 pcf). Water content repeatability 0.32–0.40 %, reproducibility 0.58–0.81 %.
- Regulatory burden: NRC annual fee 10 CFR 171.16 category 3.P $16,700/yr (small-entity caps $5,800 / $1,100). https://www.ecfr.gov/current/title-10/chapter-I/part-171/section-171.16 ; RSO, leak tests ≤12 months, secure storage, DOT hazmat transport (CDPH guide). LTRC FR 600: dosimeter badges $7,860/yr; training $5,225–$24,450 (3-yr cycle). Purchase prices: new Troxler 3450 ≈$8,000 (2009); refurbished 3440/3430 $2,500–$5,000. Humboldt EDGe: starter $10,780; lab $5,115; field $7,535.

## 4. ASTM D698 and D1557 — Proctor (reference uncertainty)
- FACT D698 precision (Reference Soils program, Method A):

| Soil | Single-op SD γd,max (pcf) / d2s | Multilab SD γd,max / d2s | Multilab SD w_opt (%) / d2s |
|---|---|---|---|
| CH | 0.5 / 1.3 | 1.4 / 3.9 | 0.7 / 1.8 |
| CL | 0.4 / 1.2 | 0.8 / 2.3 | 0.5 / 1.5 |
| ML | 0.5 / 1.3 | 0.6 / 1.6 | 0.5 / 1.3 |

- FACT D1557 precision (CL): single-operator SD 0.9 pcf (d2s 2.5), w_opt 0.3%; multilab 1.2 pcf (d2s 3.4), w_opt 0.5%.
- INFERENCE: Between-lab reproducibility of 2.3–3.9 pcf on γd,max is 2–3% of a typical 110–125 pcf value — comparable to the whole 95→98% acceptance step. Any field gauge accuracy claim tighter than ~1 pcf is beneath the reference's own noise floor.

## 5. ASTM D3740
- FACT: minimum qualifications for agencies testing soil and rock — quality system, personnel, equipment calibration, records, external evaluation. https://store.astm.org/d3740-19.html

## 6. ASTM D6780/D6780M — TDR (Purdue method) — key prior art
- FACT: D6780-19. Soils with ≤30 % retained on 19 mm; not for frozen, >40 °C, organic, highly plastic, or extremely dense soils; "acceptable for compacted fill and embankment acceptance." Procedure A: in situ + mold; Procedure B: in situ only using V1 and Vf. https://store.astm.org/d6780_d6780m-19.html
- FACT (FDOT BD-544-19): one-step method measures Ka and ECb; constants a, b, c, d, f, g; 3–4 mold calibration tests; "at least 24 hours"; not suitable for granular base or fat clays. https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/research/reports/fdot-bd544-19-rpt.pdf
- FACT (US 7,040,145, Purdue, granted 2006, expired): dry density from simultaneous solution of Ka and ECb calibration equations.
- FACT (accuracy): JTRP 1998 water content std error 1.1% vs oven; density accuracy "limited since true compacted soil density remained unknown"; 15–20 min per test. FDOT BC-353-30: a = 1.00, b = 8.50 for Florida sands (R² 0.983); ±1% scatter in w → ≈±4.4% error in ρd at w = 10%. https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/research/reports/fdot-bc353-30-rpt.pdf
- FACT (adoption): 6 of 41 agencies evaluated MDI; fair/poor; MDI discontinued ~2011.

## 6b. ASTM D2937 drive cylinder
- FACT (text mirror): natural inorganic soils without significant particles >4.75 mm; cylinders 102–152 mm, ≥850 cm³ for fill acceptance; field SDs 32–46.4 kg/m³ (2.0–2.9 pcf), 31 kg/m³ for a 13 cm cylinder; "operator dependent"; no bias statement. https://pdfcoffee.com/astm-d2937pdf-pdf-free.html

## 7. Moisture reference methods
- D2216-19 (oven, referee), D4643 (microwave), D4959 (direct heat). ERDC TR-11-42 TAE — oven 0.089, gas stove 0.232, microwave 0.28, Speedy 0.574.

## 8. Acceptance specifications (state examples)
- FACT (Hassani et al. 2017, NCDOT review of all states): 33 states use T 99 (23 require ≥95% RC; range 90–102%); 8 states use T 180; moisture ±2% of optimum in 10 states; 23 states specify no moisture window. https://connect.ncdot.gov/projects/research/RNAProjDocs/Review%20of%20US%20States%20specification-final-Hassani%20et%20al%20(2017).pdf
- INDOT 203: ≥95%; ODOT 203.07: 102%/100%/98% by γd,max band, nuclear only; NCDOT: embankment 95% T 99, subgrade 100%, 1 per 5,000 cy; PennDOT §206: 97% (100% top 3 ft); MDOT: 90–100% by item; VDOT: ≥95% embankment, 100% subgrade; Caltrans CT 231 nuclear; WisDOT CMM 815 nuclear only.

## 9. How state DOTs treat non-nuclear soil gauges
- FACT: No state specification located that names D7830, AASHTO T 399, EDG or SDG as an acceptance method for soils. Ohio and Wisconsin nuclear-only; NCDOT approves non-nuclear gauges for asphalt only; Louisiana: NDG better for soils; Idaho: not recommended; Nebraska: pursue LWD; Indiana: DCP.
- UNKNOWN: A DOT that formally withdrew approval — none found; evaluations simply ended without adoption.

## 10. Implications (INFERENCE)
1. The standards route exists (D7830, AASHTO T 399) and does not lock in an algorithm, but requires per-material lab inputs and ≥3 companion verifications.
2. The bar is D6938: ~0.3–0.5 pcf density and ~0.4% moisture repeatability, 150–300 mm depth.
3. D7830-type plate gauges sample ~0.12 ft³ (≈2 in. effective) vs 8–12 in. lifts.
4. Proctor multilab d2s of 2.3–3.9 pcf means a claim tighter than ±1 pcf cannot be demonstrated against D698/D1557 references.
5. The clearest commercial position supported by the record is QC/process control with nuclear or sand cone retained for acceptance.

## Sources
See URLs inline above. Key: ASTM store pages (D7830-25, D1556-24, D6938-23, D698-12(2021), D1557-12(2021), D3740, D6780-19, D2216, D4643, D4959); NCHRP Synthesis 456; Idaho RP 210; ERDC ADA581212, TR-11-42, TR-16-28; Nebraska B016.0165-2011; Delaware DCT Rpt 220; LTRC FR 600; KTC 2021 (ROSA P dot/64617); TxDOT 0-4835-1; FDOT BD-544-19 and BC-353-30; Purdue JTRP 27/30; 10 CFR 171.16; CDPH portable gauge licensing guide; Hassani et al. 2017; state DOT spec pages (INDOT, ODOT, NCDOT, PennDOT, MDOT, VDOT, Caltrans, WisDOT).
