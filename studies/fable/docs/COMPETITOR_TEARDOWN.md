# COMPETITOR TEARDOWN — Why incumbents cost $8k–$15k, and whether $999 is economically plausible

**Labels:** FACT (sourced in `research/R2_incumbents_and_market_research.md`) · INFERENCE · UNKNOWN. Two premise corrections first.

- **Troxler EGauge 4590 is not a non-nuclear impedance device.** FACT: it uses a 90 µCi Cs-137 gamma source (NRC licence-exempt) with a NaI detector for density under ASTM D8167; only its companion Model 6760 moisture probe is dielectric. Its DOT record: density R² 0.94 vs NDG (ERDC 2016), 82.5 % of density pairs within ±5 % (Kentucky 2021); moisture probe *rejected* by Iowa DOT (2022) and only 48 % within ±5 points in Kentucky. The one recent device with agency approvals kept a (tiny) source for density and failed on electrical moisture.
- **Humboldt EDG (H-4114) is discontinued**; its successor EDGe (H-6500, $10,780 complete / $7,535 field / $5,115 lab, FACT) moves the soil calibration into the Proctor mold (AASHTO T 399). No independent field evaluation of the EDGe was found (UNKNOWN).

---

## 1. What the incumbents are

| Device | Principle (FACT) | Calibration workflow (FACT) | Price (FACT where sourced) | Independent accuracy record (FACT) |
|---|---|---|---|---|
| TransTech SDG 200 | Non-contact planar concentric-ring sensor, 300 kHz–40 MHz EIS, ~80 frequencies; empirical 2nd-order model with 13 index-property inputs; 5-point cloverleaf; steel standardization plate | Proctor + gradation + Atterberg entry; 3–5 companion tests for wet-density and moisture offsets | US list UNKNOWN ("call"); Idaho cost table unreadable ($12–18k range, UNVERIFIED) | ERDC: R² 0.17 uncorrected → 0.87 with correction + field point; "difficulty distinguishing small changes in density"; Idaho: not recommended for QA; D7830 Table 2 dry-density repeatability 3.9–5.0 pcf on sand |
| Humboldt EDG / EDGe | 4 steel darts, 3.0 MHz (EDG) or 10 kHz–40 MHz (EDGe), < 1 V p-p; |Z| → wet density, C/R → water; thermistor | EDG: ≥ 6 companion spots (2 densities × 3 moistures); EDGe: electrodes in the Proctor mold during D698/D1557 | EDGe $5,115–$10,780; used EDG asking $13,888 | Nebraska: mean |Δ| 9.9 pcf, pass/fail agreement 39.8 %; Delaware: 2–3 pcf RMSE field-calibrated, 3.6–3.9 mold-calibrated (in-sample); Vermont: 2.5 pcf offset, R² 0.91; Idaho: good with NDG soil model, "complex field correlation," fails on CH |
| Troxler 3440/3450 (nuclear) | Cs-137 gamma + Am-Be neutron | Daily standard count; annual calibration; moisture verification on new materials | ≈ $8,000 new (2009); InstroTek MC-3 Elite $13,766 (2025); refurbished $2,500–6,500 | Repeatability 0.26–0.46 pcf (D6938); the reference everything else is judged against |
| Troxler EGauge 4590 | Low-activity gamma (density) + dielectric probe (moisture) | Factory calibration; optional sand-cone density offsets and 3–25-sample moisture profiles | UNKNOWN | See above |
| Durham Geo/Campbell MDI (TDR) | Purdue one-step TDR, K_a + EC_b | 3–4 mold points per soil, ≥ 24 h | Discontinued ~2011; price UNKNOWN | NJDOT: 2–25 pcf low on aggregate; Vermont: 7 pcf offset; TxDOT: implausible readings |
| Chinese EDG/SDG look-alikes | 3 MHz dart consoles; ±1–3 % claims copied from Humboldt | as EDG | $2,000–5,100 listing prices | None found |
| Commodity soil moisture probes (Acclima TDR-315N, METER TEROS 12, Campbell CS655) | TDR or 70 MHz capacitance + bulk EC | Soil-specific for ±1 % VWC, factory ±3 % | $300–330 | Well characterized for θ; do not give density |
| Stiffness alternatives (GeoGauge $7,392; LWD $9,576–10,982; DCP $2,085) | Vibration stiffness / drop-mass deflection / penetration | Agency modulus targets | as listed (Humboldt, FACT) | LWD recommended by 69 % of evaluating DOTs; GeoGauge poor-fair; DCP recommended by 65 % |

## 2. Cost stack — why $8k–$15k

INFERENCE, decomposed per the brief, with the evidence for each.

| Component | Nuclear gauge | Electrical gauge (SDG/EDGe) | Evidence / reasoning |
|---|---|---|---|
| Electronics | Low hundreds of dollars (counters, HV, MCU) | $100–250 (EIS front end, tablet excluded) | EDGe field unit is 3× AAA and a BLE sensor; a $2–4k clone exists; TransTech's own patents describe DDS + comparator circuits |
| Mechanical | Significant: shielded source housing, tungsten shielding, source rod mechanism, cast body (29–35 lb) | Modest: machined template, darts, or 11-in puck; case | Gauge weights and constructions (FACT) |
| Radiation source & safety | Cs-137 + Am-Be sources, leak-test certification, security features | None | 2005 NRC rulemaking, licensing guides (FACT) |
| Calibration | Factory calibration on density/moisture standard blocks; annual recalibration ≈ $1,000 all-in | Factory standardization plate; per-soil calibration is *customer* labour | Lastrada blog; SDG manual (FACT) |
| Certification/testing | NRC/agreement-state device registration (sealed-source & device registry); DOT hazmat packaging | EMC (EN 61000/61326), BLE modular grant | SDG lists EN 61000-4 (FACT) |
| Sales/distribution | Dealer network (Gilson, Humboldt, Atlantic Supply, Groff, Hoskin…) with 25–40 % margins (ASSUMPTION, typical) | Same dealers | Dealer listings "call for price" (FACT) |
| Support/training | Radiation safety training courses (a revenue line); gauge-operator certification | Workflow training; calibration consulting | APNGA, LTRC training costs $5–24k per 3-yr cycle (FACT) |
| Warranty | 1 yr; 30+ yr service life | 1 yr | LTRC FR 600 (FACT) |
| Liability | Industry-standard; disputes are about operator misuse, not the gauge | UNKNOWN — no litigation found; the risk is "not in the spec" | Eng-Tips dispute thread (FACT) |
| Volume | ~22–25k gauges in US service (2005); ~1,100 NRC + ~4,000 agreement-state licensees; Troxler ≈ $32M revenue | SDG/EDG volumes UNKNOWN; TransTech ≈ $6M revenue across PQI + SDG + profilers | Federal Register 2005; ZoomInfo/RocketReach estimates (FACT, low confidence) |
| Regulatory burden (owner side) | $16,700/yr NRC fee (small-entity caps $1,100–5,800), RSO, leak tests, dosimetry ($7,860/yr for one agency), hazmat transport | None | 10 CFR 171.16; LTRC (FACT) |
| IP | Old, largely expired; not a pricing factor | TransTech ~19 active US patents; EDG LLC one broad patent | Justia assignee lists (FACT) |
| Defensibility | Agency acceptance in every state; 70 years of specs written around D6938/T 310 | None for soils acceptance | State spec review (FACT) |

**Where the money actually goes (INFERENCE):** at TransTech's scale (~$6M, a few hundred gauges a year across all products) the fixed costs — engineering, ASTM/AASHTO standardization, DOT trials, dealer network, warranty, factory calibration, marketing to 51 DOTs and thousands of CMT labs — are amortized over hundreds of units, which alone justifies a $10k price without exotic hardware. The nuclear gauge's price additionally carries the source, shielding, and registry costs, but its *owners* bear the far larger regulatory cost of ownership — which is the non-nuclear gauge's entire sales pitch, and has been since 2002.

## 3. Is an $800–$1,500 product economically plausible?

INFERENCE.
- **Unit economics: yes.** Fully loaded COGS $270–380 at 1,000/yr (BOM §3) gives 60–73 % gross margin at $999. A $2–4k clone already proves the hardware cost floor.
- **Volume: doubtful.** The entire US non-nuclear soil-gauge installed base after 20 years is small enough that no DOT survey could find more than 5–12 agencies that had *evaluated* one. Realistic first-years sales of a new entrant with no agency acceptance: low hundreds per year (ASSUMPTION). At 200/yr, COGS rises to $330–470 and the fixed costs below dominate.
- **Fixed costs the price does not cover:** an ASTM/AASHTO-conforming validation programme (VALIDATION §4: ≥ 3 projects × ≥ 30 pairs, 3 soils × 29 pairs lab) ≈ $150–300k with a partner lab; DOT evaluations (years, uncontrollable); FCC/CE ≈ $30k; app + firmware + calibration software ≈ $300–600k; IP resolution on EDG '796 and Troxler '946 (PATENT_LANDSCAPE) — an IPR alone is $300–500k (ASSUMPTION, typical). A $999 device selling 200–500/yr cannot fund this; a $2–4k device barely can (see: TransTech's scale).
- **Hidden cost that kills the premise:** the customer must still own or hire the reference instrument (nuclear gauge or sand-cone crew) to perform the companion tests the standard and the physics both require (CALIBRATION §3). The $999 saving is against a $3–8k gauge whose real cost to the owner is the licence, and the licence stays.
- **Channel:** dealers make $250 on a $999 gauge vs $2,500 on a nuclear gauge; expect no channel enthusiasm (ASSUMPTION).

**Conclusion:** the hardware can be built and sold at $999 with a healthy unit margin; the *business* is implausible because the market that would buy it (acceptance testing) does not accept the method, the market that might (contractor QC, military contingency) is small and already served by $2–4k clones, and the fixed costs of validation, standards and IP are those of a $10k product. Price was never the barrier; TransTech and Humboldt did not fail to sell SDGs and EDGs because they cost $10k.

## 4. Where the market is actually moving (context for the pivots)

FACT. LWD modulus acceptance (Indiana, Minnesota; Maryland Proctor-mold target modulus), DCP acceptance (Indiana), intelligent compaction demonstrations in 24 states, FHWA 2024 IC guidance; Troxler's licence-exempt EGauge for density; commodity TDR/capacitance moisture probes at $300 with ±1 % VWC after soil calibration; smartphone photogrammetry for hole volume "within four pcf" (FHWA/Arkansas 2024, research stage).

INFERENCE. The unmet needs a low-cost electrical sensor can serve are: (i) fast, cheap **moisture** for compaction control (the one thing every electrical method does well, and the thing the EGauge's dielectric probe failed at — a real, current gap); (ii) a **relative compaction-growth meter** for contractors (process control, pairs with pass counts); (iii) the moisture half of an **electrical-moisture + mechanical-density** destructive test that is cheaper and faster than sand cone + oven. None of these is the product in the brief.
