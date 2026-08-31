# ASTM GAP ANALYSIS — The proposed instrument against ASTM D7830/D7830M-25

**Labels:** FACT · INFERENCE · ASSUMPTION · UNKNOWN. **Access caveat (FACT):** only the ASTM store page (scope, significance and use) of the 2025 edition was accessible. Section-level requirements below come from third-party copies of the 2013 and 2014(2021)e1 editions (see `research/R1_astm_standards_research.md`). Anything that may have changed in -25 is marked UNKNOWN. The full purchased standard ($80) is required before any conformity statement.

**Vocabulary (deliberately separated):**
- *Instrument capability* — what the hardware can physically measure and how well.
- *Test-method conformity* — whether a test run with the instrument follows every mandatory step of D7830 (or D7698/AASHTO T 399 for pin-type gauges).
- *Agency/project acceptance* — whether an owner's specification allows results from that method to be used for acceptance. ASTM does not approve products; "ASTM-approved" is not a thing and must never appear in marketing.

---

## 1. Which standard actually applies

FACT. D7830 was written around a 280 mm circular *surface* sensor sweeping 30 kHz–50 MHz (SDG-type). Pin-type complex-impedance gauges (EDG) are covered by **ASTM D7698-21** (3.0 MHz "Complex-Impedance Measuring Instrument") and **AASHTO T 399-22** (10 kHz–40 MHz, lab-calibrated). ASTM D6780-19 covers TDR spikes.

INFERENCE. The preferred electrical architecture (rigid 4-pin swept impedance, SENSOR_ARCHITECTURES A2) is closer to D7698/T 399 than to D7830; a TDR probe is D6780. A workflow could be written to satisfy D7830's *procedural* requirements (soil model inputs, companion verification, temperature, reporting) regardless of sensor type, but the apparatus description in D7830 §6–7 (circular sensor, IR thermometer) may not literally describe a pin array — UNKNOWN whether -25 broadened the apparatus clause. Counsel/standards consultant question, not an engineering one.

## 2. Requirement-by-requirement

| D7830 element (edition where seen) | Requirement (FACT unless noted) | Proposed instrument/workflow | Status |
|---|---|---|---|
| §1 Scope | Non-frozen unbound soil and soil-aggregate; total density, gravimetric water content, relative compaction by measuring electromagnetic (intrinsic) impedance; QC of earthwork; -25 store text adds "and acceptance" | Same quantities | Straightforward (scope fit) |
| §4 Summary | Correlate measured impedance spectrum to "an empirical model and other calibration checks"; 30 kHz–50 MHz (2013 text) | Swept 10 kHz–100 MHz; empirical soil model from Proctor-mold calibration | Straightforward; frequency range stated only descriptively — UNKNOWN whether -25 mandates a range |
| §6 Interferences | T between 10 and 40 °C; metal, organics, high iron, volcanic rock, cemented particles, recycled/asphalt/cement/lime/fly-ash materials, elevated pore-water conductivity, far-from-optimum moisture, < 80 % compaction, large air voids, high-tension lines, oversize (D4718) | Same physics applies; the proposed same-soil spectral gate is a *stronger* control than the standard asks for | Straightforward to document; **needs physical validation** that the gate detects the listed interferences |
| §6.10 Measured volume | ~0.0034 m³ under a 280 mm sensor (≈ 55 mm effective depth, INFERENCE) | Pins 150–200 mm deep interrogate a larger, deeper volume (INFERENCE) | Capability likely exceeds the described apparatus; conformity to the *description* UNKNOWN |
| §7 Apparatus | Electronic circuitry, rugged housing, IR surface thermometer ±0.5 °C | Circuitry yes; housing yes; **bulk thermistor instead of/in addition to IR** | Add an IR thermometer to conform literally; PHYSICS §2.4 says surface T is insufficient physically — potential *conformity without capability* |
| §8 Soil model / calibration | Associate soil with correct predetermined model; inputs may include D698/D1557 maximum density and optimum w, % > 75 mm and 75–19 mm, Cu, Cc (D422/D6913), LL, PL (D4318); **verify gauge w and density against another accepted method on any new material; ≥ 3 companion sets at different water contents** | Proctor-mold electrical calibration supplies the model; index tests already required; companion verification is a workflow requirement the product must enforce in software | Straightforward procedurally; **burden is the value-proposition problem** (CALIBRATION.md §3) |
| §8 reference methods | Density: D1556, D2167, D2937, D6938; water: D2216, D4643, D4944, D4959 | Any of these; the software must record the companion test ID | Straightforward |
| §9–10 Procedure | Smooth level surface, no loose material; readings (SDG: 5-point cloverleaf); surface temperature; apply offsets | Pin insertion, template seating, thermistor reading; multi-placement average | Needs full standard for mandatory steps (UNKNOWN); pin insertion is not described in D7830 |
| §11 Report | UNKNOWN (text not recovered); D6938-style list probable (INFERENCE): ID, location, material, lift, operator, gauge S/N, mode, standardization, corrections, lab maximum density, wet/dry density, w, % compaction | App-generated report with all fields, calibration lineage, spectral-gate result | Straightforward once the list is known |
| §12 Precision and bias | Precision defined by ≥ 20 repeat placements at one spot; Table 2 representative SDs: SP wet density 84–104 kg/m³, dry 62–80 kg/m³; CL 9–14 / 6–8; silty sand-gravel 30–64 / 24–48. Bias: no statement possible | Product must publish its own repeatability by soil type in the same format | **Needs physical validation** (VALIDATION_PLAN §4.1); note that merely matching Table 2 is 3.9–5.0 pcf dry-density repeatability on sand — not acceptance grade |
| D3740 note | Results depend on personnel competence and equipment suitability; agencies should meet D3740 | Calibration records, verification intervals, operator qualification in software | Straightforward; a market reality for acceptance testing |

## 3. Classified list

**Requirements that appear straightforward:** scope fit; documenting interferences; entering index properties; recording companion tests; report generation; D3740-compatible record keeping; rugged housing; frequency-range description.

**Requirements needing physical validation:** the §12 precision statement per soil type (20 re-placements × operators × locations); demonstrating that the interference list in §6 is either handled or detected; demonstrating the offset/verification workflow converges in ≥ 3 companion sets; temperature range 10–40 °C behaviour; any claim about measured volume/depth.

**Requirements needing the full purchased standard (-25):** exact apparatus clause (does it admit penetrating electrodes?); mandatory procedure steps and number of readings; report contents; whether -25 added an acceptance criterion for the companion verification (e.g., a tolerance) or changed the frequency range; what changed between -14(2021)e1 and -25 (17 → 18 pages; scope text now "quality control and acceptance").

**Areas where the proposed product may not conform:**
- If the apparatus clause still describes a circular surface sensor, a pin array is a D7698/T 399 device, not a D7830 device (UNKNOWN).
- If the product refuses to report when the spectral gate trips (our recommended FMEA control), the standard's procedure may not contemplate a "no result" state — it expects offsets, not refusals. A "no result" is defensible under §6 interferences but should be checked against -25 wording.
- The IR thermometer requirement: conform by including one, but do not rely on it (PHYSICS §2.4).
- Precision: if the product cannot beat Table 2 by a wide margin, it conforms to the standard's *format* while being useless for acceptance (VALIDATION_PLAN §3). Conformity ≠ utility.

## 4. Instrument capability vs conformity vs acceptance — the three-way gap

INFERENCE.
1. **Capability**: PHYSICS/CALIBRATION show 1.5–2 pcf under identical conditions, 3–8 pcf under field drift, for the best electrical architecture with project-specific calibration.
2. **Conformity**: a D7830/D7698/T 399-conforming test *can* be run with such an instrument; the standards do not set an accuracy floor (bias "cannot be determined"; precision is whatever the manufacturer measures). Conformity is a workflow and documentation exercise the founders can complete.
3. **Acceptance**: FACT — no state specification was found that names D7830, D7698, T 399, EDG or SDG as an acceptance method for soils; Ohio and Wisconsin are nuclear-only; NCDOT/LTRC allow non-nuclear gauges for *asphalt* only with core correlation; NCHRP 456 records a consensus against recommending any non-nuclear density device; Idaho's own study did not recommend them for QA. Acceptance is granted by owners after multi-year evaluations, and the evaluations of D7830/D7698 devices already exist and were negative.

**Conclusion:** the standards route is open and inexpensive; it is not the bottleneck and it confers no market access by itself. The product would enter the market with the same standards status Humboldt and TransTech have had since 2013–2021, and their acceptance record is the forecast.

## 5. Positioning that is defensible

- "Test method: ASTM D7830 / ASTM D7698 / AASHTO T 399 (as applicable); companion verification per §8 required for each new material." Never "ASTM approved/certified."
- "For in-process quality control; acceptance testing per the owner's specification" — D7830's original §1.1.1 intent.
- Publish the §12-format precision table per soil type from the validation programme, including the soils where the gauge is poor.
