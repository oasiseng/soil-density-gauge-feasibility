# R2 — Incumbent Devices, Competitors, and Market Economics (research memo)

*Research memo compiled 2026-08-31 by a research subagent for the Fable feasibility study. Labels: FACT (sourced) · INFERENCE · UNKNOWN. Caveat: several PDFs were only readable via a summarizing fetch; the Idaho RP 210 cost table returned inconsistent numbers across three extractions and is flagged UNVERIFIED.*

---

## A. Devices

### A1. TransTech Systems SDG 200
- FACT: TransTech Systems Inc., founded 1994, Latham NY; ~25 patents; acquired Ames Engineering 2024. Third-party estimates ~$6.1M revenue, 12–30 employees. https://www.cbinsights.com/company/transtech-systems ; https://rocketreach.co/transtech-systems-incorporated-profile_b4433d60fa0cadf1
- FACT (principle): Electrical Impedance Spectroscopy, "300 kHz to 40 MHz," non-contacting standoff planar sensor (concentric-ring coplanar-waveguide type), complex permittivity; Maxwell-Wagner relaxation region ~0.2–30 MHz used as moisture-sensitive; power-law mixing equation k = [θ·k_w + (1−φ)·k_s + φ·k_a]^(1/n), n≈0.46; second-order parametric model "sensitive to the specific surface area of the material" → gradation and Atterberg inputs required. https://theasphaltpro.com/wp-content/uploads/2020/07/TransTech%E2%80%99s-PQI-and-SDG-Technology-Technical-Whitepaper-1.pdf
- FACT (manual): "The SDG 200 currently uses an empirical model… Correlating the gauge to an alternate method is required for determination of absolute density and water content values." https://transtechsys.com/pdf/SDG200Manual.pdf
- FACT (specs): 11-in base; "designed for use on a standard 12in (30cm) un-compacted layer"; 14.2 lb; 7.2 V 14 Ah NiMH ~8 h; Windows CE touchscreen; GPS; −20 to 55 °C; EN 61000-4-2/-3/-8. Accuracy claim "Wet Density ±2%, Water Content ±2%." https://transtechsys.com/pdf/sdg200brochure.pdf
- FACT (workflow): daily standardization on serialized steel plate; Material entry with 13 inputs (Proctor, gradation fractions, Cu, Cc, LL, PL); smooth surface; 5 readings in cloverleaf ~10 s each; optional offsets from 3–5 companion tests; annual factory recalibration recommended.
- UNKNOWN: US list price (dealers: "Call for Price"). Idaho RP 210 extractions gave $12,000–$18,000 — UNVERIFIED.
- FACT (evaluations): ERDC 2013: R² 0.17 uncorrected → 0.83 → 0.87 with one field point; "difficulty distinguishing small changes in density for a single soil type"; "not recommended as a QC/QA tool in critical or permanent infrastructure." https://apps.dtic.mil/sti/tr/pdf/ADA581212.pdf — Idaho RP 210: corrected SDG most favorable of NNDGs but none recommended. — Kentucky MS thesis 2014: equivalent wet unit weight with soil-specific calibration. https://uknowledge.uky.edu/ce_etds/20
- FACT: TransTech CASE (later hybrid) — ERDC 2016: per-soil R² 0.35–0.38; "internal algorithms do not provide a valid moisture or density reading." https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf

### A2. Humboldt EDG (H-4114SD.3F) and EDGe (H-6500 series)
- FACT: Origin US 6,963,205 (priority 2002, granted 2005; inventors Lundstrom, Anderson, Straley, Ehni, Word; assignee individuals). H-4114SD.3F now "Discontinued — replacement available." https://www.humboldtmfg.com/electrical-density-gauge-edg.html
- FACT (principle): 3.0 MHz sinusoid between steel dart pairs; measures I, V, phase via 1 kΩ sense resistor and PLL; computes R, C, Z, C/R; wet density vs Z and unit weight of water vs C/R regressions per soil; thermistor temperature correction. Hartley oscillator, synchronous detectors. ASTM D7698-21 codifies the 3.0 MHz "Complex-Impedance Measuring Instrument." https://store.astm.org/d7698-21.html — EDGe sensor spec: 10 kHz–40 MHz, <1 Vpp, <0.32 mW. https://www.humboldtmfg.com/datasheets/EDGe_DataSheet.pdf
- FACT (depth): darts 4–12 in; four darts on template in opposing pairs. Accuracy claim: dry density "within 3%," moisture "within 2%."
- FACT (EDG workflow): 5-min warm-up; drive 4 darts; A-A pair test, B-B pair test; soil model requires minimum 6 spots (2 densities × 3 water contents) with companion tests. https://www.humboldtmfg.com/manuals/H-4114SD.3F_MANUAL-0317.pdf
- FACT (EDGe): H-6500.3F complete $10,780; field unit $7,535; lab unit $5,115. Lab unit takes electrical readings in the Proctor mold during D698/D1557 so the soil model is built with the Proctor test; requires customer-supplied Windows tablet with BLE. Claims "Better than ±1%" moisture, "±2 lb/ft³" wet density. https://www.humboldtmfg.com/electrical-density-gauge-model-e-edge.html ; https://myerstest.com/product/electrical-density-gauge-model-e-edge/
- INFERENCE: EDGe does not eliminate per-soil calibration; it moves it into the Proctor test.
- FACT (evaluations): Idaho: EDG good with NDG soil model, "complex field correlation procedure," "cannot operate on highly plastic clays." NCHRP 456: 12 DOTs evaluated, "fair or poor." TxDOT 2006: "none ... feasible to replace the nuclear gauge." Salinity study (MDPI Minerals 2024): 3 ppt salinity → ~5% dry-density error. https://www.mdpi.com/2075-163X/14/3/231
- FACT: Used H-4114SD.3F eBay asking $13,888.

### A3. Troxler — 3430/3440/3450 and EGauge 4590
- **Premise correction — FACT:** EGauge 4590 uses a 90 µCi Cs-137 gamma source (NRC license-exempt) with NaI scintillator for density; only the companion Model 6760 moisture probe is dielectric (Bluetooth, three factory profiles, "base-line moisture value"). https://troxlerlabs.com/wp-content/uploads/2022/09/UM-4590-4590-User-Manual-Ed-3.7.pdf
- FACT (EGauge): 35 lb; direct transmission 2–8 in (9–12 in with long counts); repeatability 0.3 pcf; factory calibration; density offsets from sand cone optional. Evaluations: ERDC 2016 R² 0.94 vs NDG density; moisture probe R² 0.86–0.89, "less accurate technology." Kentucky 2021: only 48% of moisture readings within ±5 points. Iowa DOT 2022: approved EGauge for wet density only, **rejected the moisture probe**. https://rosap.ntl.bts.gov/view/dot/73654
- INFERENCE: the incumbent with the most credible license-free density story still fails on electrical moisture.
- FACT (3440 Plus): 29 lb; 8 mCi Cs-137 + 40 mCi Am-241:Be; precision ±0.21 pcf DT @125 pcf (1 min), ±0.32 pcf moisture. https://www.troxler.ca/pdf/3440plusspec.pdf
- Prices: Troxler 3450 new ≈$8,000 (2009, incl. cal + leak test); InstroTek MC-3 Elite new $13,766 (2025); refurbished Troxler 3430/3440 $2,500–$5,000; CPN MC1 $4,500–$6,500. https://certifiedmtp.com/instrotek-mc-3-elite-nuclear-soil-moisture-density-gauge/ ; https://www.atsnuc.com/refurbished-gauges
- Annual cost pieces: NRC 3.P fee $16,700 (1–5 locations), small-entity $1,100/$5,800; agreement-state fees vary (UNKNOWN); leak test ≤12 mo; RSO; HAZMAT training; calibration ~$1,000/gauge/cycle incl. shipping and 1–2 weeks downtime; disposal ~$450; typical licensee 5–6 gauges. https://www.federalregister.gov/documents/2005/01/12/05-590/security-requirements-for-portable-gauges-containing-byproduct-material

### A4. Durham Geo / Campbell MDI (Purdue TDR, ASTM D6780)
- FACT: TDR Ka in situ + in mold; Ka = a + b·w·(ρ_w/ρ_d); ~30 min per location; discontinued ~2011. Six of 41 DOTs evaluated; barriers complexity and duration. Price UNKNOWN.

### A5. Other competitors and commodity comparators
- Humboldt GeoGauge H-4140: $7,392; NCHRP: half found poor-to-fair; Idaho: no correlation of stiffness with density. https://www.humboldtmfg.com/geogauge.html
- LWD (ASTM E2583/E2835): Humboldt $9,576–$10,982; NCHRP: 69% of evaluating DOTs recommended; Indiana, Minnesota modulus specs; Maryland Proctor-mold target modulus. Arduino/ADS1262 LWD kit built for ~$180 (MDPI Sensors 2023). https://www.mdpi.com/1424-8220/23/24/9710
- DCP (ASTM D6951): Humboldt dual-mass $2,085; 65% of DOTs recommended.
- Intelligent compaction: FHWA 2024: "dry density measurements showed very weak correlations with both ICMVs." https://www.fhwa.dot.gov/pavement/pubs/hif24097.pdf
- Chinese EDG/SDG look-alikes: listing prices $2,000–$5,100 (Hebei Gaotiejian, WIN Tianjin, Nanjing T-Bota, etc.); Tianpeng EDG-1S 9 kg, claims ±1%, cites D7698. https://www.accio.com/plp/sdg-200-soil-density-gauge ; https://www.testmould.com/density_determination/non-nuclear-soil-electrical-density-gauge-edg-1s.html — INFERENCE: a 3 MHz two-probe impedance console can be manufactured and sold profitably for ~$2k.
- Commodity moisture probes: Acclima TDR-315N $322–331; METER TEROS 12 ~$299; Campbell CS655 VWC ±1% with soil-specific calibration (EC<3 dS/m), ±3% factory, bulk EC ±(5% + 0.05 dS/m). https://www.campbellsci.com/cs655 — INFERENCE: $300 buys VWC to ±1–3% after soil-specific calibration; converting to gravimetric w requires dry density — the circularity every electrical gauge must break.
- Startups 2020–2026: none found (negative result). FHWA/Arkansas 2024 phone photogrammetry "within four pcf," research stage. https://rosap.ntl.bts.gov/view/dot/78901
- Market report claiming $192.76M (2026) non-nuclear soil gauge market — INFERENCE: implausible given visible product base.

## B. Why incumbents cost $8k–$15k
- FACT: NRC (2005): 22,000–25,000 portable gauges in US; ~1,100 NRC + ~4,000 Agreement-State licensees; 5–6 gauges per licensee. No newer count (UNKNOWN).
- SDG/EDG unit volumes UNKNOWN. Troxler ~$32M revenue, 51–200 employees (ZoomInfo estimate); TransTech ~$6M.
- INFERENCE: cottage industry — few hundred to low-thousands of gauges/year industry-wide. NRE, ASTM/AASHTO standardization, DOT trials, dealer network, calibration labs, warranty amortized over very few units explains $8–15k without exotic hardware.
- Regulatory: electrical gauges have no radiation regulation; SDG lists EN 61000 EMC; BLE radios need FCC/ISED modular certs; no FCC IDs for Humboldt/TransTech located (UNKNOWN).
- FACT: NCHRP 456 barriers: need for new equipment (21), contractor unfamiliarity (20), lack of trained personnel (15), lack of confidence (12). Eng-Tips: "most state and federal agencies have not recognized the SDG for acceptance testing yet." https://www.eng-tips.com/threads/transtech-system-soil-density-gauge-sdg-200.419010/
- Liability: no litigation over a non-nuclear gauge passing bad compaction found (UNKNOWN). One nuclear-gauge misuse dispute (~$110k claim) documented. INFERENCE: the industry tolerates operator-driven error in nuclear testing; it does not tolerate a device not named in the owner's spec.
- Addressable market: NRC ~5,100 licensees / 22–25k gauges is the best proxy. Fermi estimate 15–75 million spot tests/year in US — unsourced.

## C. Internal electronics and workflows
- EDG: 3.0 MHz Hartley oscillator → 1 kΩ sense resistor → synchronous detectors → PLL phase → MCU. EDGe spec suggests DDS-swept low-power front end (INFERENCE).
- SDG 200: non-contact planar sensor, 300 kHz–40 MHz (~80 points), complex permittivity fitted to second-order model with SSA inputs; steel standardization plate. US 10,161,893 describes TransTech's generic EIS architecture: DDS, comparator measuring magnitude/phase of transmitted vs return, Z = R + iX, regression/ANN mapping. https://patents.google.com/patent/US10161893B2/en
- EGauge: gamma transmission + Bluetooth dielectric probe in the same hole.

## Synthesis (INFERENCE unless noted)
1. The hard problem is unchanged since 2002: two observables (permittivity, conductivity, or spectral shape) must resolve three unknowns (dry density, water content, soil electrical "type" incl. salinity/SSA). Every incumbent closes the loop with soil-specific calibration.
2. A $2–4k Chinese EDG clone exists, so hardware cost is not what keeps US prices at $8–15k.
3. Acceptance, not accuracy, gates revenue. No DOT recommends any non-nuclear density gauge for soils.
4. Realistic accuracy bar: EGauge R² 0.94 vs NDG; EDG "within 3%/2%" on calibrated soils; SDG R² 0.83–0.87 after correction; commodity probes ±1–3% VWC.

## UNKNOWN list
US list prices for SDG 200, PQI 380, 3440 Plus new, EGauge; Idaho cost tables; unit sales volumes; FCC filings; 6760 probe design; EDGe independent evaluations; Japanese RI market; technician forum threads beyond Eng-Tips; state fee schedules; current gauge/licensee count; number of CMT firms/technicians/tests per year; any low-cost gauge startup or SBIR award (negative result).

## Sources
Inline above. Principal: TransTech white paper, SDG 200 handbook and brochure; Humboldt EDG/EDGe pages, datasheets and manuals; US 6,963,205; US 10,161,893; Troxler EGauge manual/brief, 3440 Plus spec; ERDC ADA581212, TR-16-28; Idaho RP 210; NCHRP 456; TxDOT 0-4835-1; KTC 2021; Iowa DOT 2022; FDOT BC353-30; CertifiedMTP, ATS Nuclear, Eng-Tips prices; Federal Register 2005; 10 CFR 171.16; CDPH guide; APNGA; Lastrada calibration blog; Humboldt GeoGauge/LWD/DCP; MDPI Sensors 2023; FHWA HIF-24-097; Maryland LWD report; Accio/Tianpeng/WINTESTING clone listings; Campbell CS655; Acclima; ROSA P 78901; Research and Markets.
