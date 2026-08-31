# PATENT LANDSCAPE — Claim-oriented map for counsel (engineering landscape, not a legal opinion)

**Status date:** 2026-08-31. **Labels:** FACT (record fetched from Google Patents / Justia / USPTO PPUBS) · INFERENCE · UNKNOWN. Full claim quotations, family tables and URLs are in `research/R3_patent_research.md`; this document organizes them by *what could stop commercialization* and hands counsel a structured starting point. Nothing here is a freedom-to-operate opinion. Maintenance-fee status, prosecution histories and PTA/terminal-disclaimer details were **not** verified at PatentCenter and must be.

Candidate architectures referenced (SENSOR_ARCHITECTURES.md): (a) surface ring array, multi-frequency; (b) penetrating bare-pin 4-electrode swept impedance (**preferred electrical route**); (c) coaxial/TDR spikes; (d) single-frequency capacitance plate; (e) hybrid impedance + mechanical (mini-LWD/accelerometer or static penetrometer); (f) fixed-electrode relative-change meter; (g) electrical moisture + mechanical density.

---

## 1. Executive summary for counsel

1. **The core commercial method is public domain.** "Measure RF impedance/dielectric + conductivity of in-place soil; regress against Proctor-calibrated wet density and water content; compute dry density" is fully disclosed in expired **US 6,963,205** (EDG, 3 MHz, 4 steel pins; expired 2023-08-18), **US 7,219,024** (TransTech, 10 kHz–30 MHz concentric plate, neural-net material model, depth/compaction corrections; expired 2025-05-19), **US 7,040,145** (Purdue TDR, K_a + EC_b → ρ_d and w; expired 2024-02-17), **US 3,769,581** (König 1973, 200 Hz conductance → dry unit weight with two-standard-soil calibration), and **US 8,011,248** (Troxler, "two or more frequencies … calibration curve … determine a moisture content and a density"; anticipated expiration **2026-08-30**, i.e., yesterday — verify PTA). FACT for each record.
2. **One active patent reads on every architecture: EDG LLC US 11,041,796** (granted 2021-06-22, expires ~2039-01-23). Claims 1 and 7 recite electrodes + input signals + response signals + "comparing … to one or more empirically derived correlations for the type of the porous material." Not designable-around without abandoning soil-specific calibration, which the physics requires. INFERENCE: heavily anticipated by '205 (the assignee's own expired patent), '024, '145, '581, CSIRO '021; its only continuation was abandoned; first maintenance fee (due ~2024-12 to 2025-06) status UNKNOWN. **This is the item to resolve first** (fee status → file wrapper → invalidity opinion or license).
3. **TransTech's active portfolio is geometry- and circuit-specific and designable-around with real (not cosmetic) changes**: bare pins (avoids '893 sheath), no grounded separator between electrodes (avoids '922/'920/'565 backer plate — note '565 cl. 2 issued 2026-02-24 and is the broadest), galvanic contact (avoids '061 cl. 8), one electrode configuration → one bulk value (avoids '052 sub-voxel/tomography), digital I/Q demodulation against the known excitation rather than an analog reference channel with magnitude/phase detectors (arguably avoids '155/'040/'101 and pending 2025/0377325 — needs claim construction). TransTech has been the target of a declaratory-judgment suit (InstroTek v. TransTech, E.D.N.C. 5:21-cv-265, 2021; outcome UNKNOWN), i.e., it has asserted or threatened.
4. **Troxler US 8,984,946 (to 2028-06-02)** blocks EM + acoustic/seismic-detector fusion (architecture e with accelerometer) and, via claim 11 as paraphrased, EM + temperature-sensor correction — which every impedance gauge does. **Obtain claim 11 verbatim before design freeze.** Sister **US 9,880,146 (to 2027-05-15)** may carry similar claims (UNKNOWN). The rest of the Troxler 2005 family shows anticipated expiration 2026-08-30.
5. **Architecture (c) TDR spikes has the cleanest IP** (Purdue family expired; D6780 public); architecture (b) sits almost entirely on expired art except for '796 and the Troxler temperature claim.

## 2. Bucket table

| Bucket | Patents (FACT: status per Google Patents) | Consequence |
|---|---|---|
| Expired / lapsed — free art | EDG 6,963,205; Anderson 6,380,745 (Wenner/dipole in Proctor mold); Lundstrom 7,239,154 (pin taper); TransTech 5,900,736, 6,414,497, 6,803,771, 7,219,024, 9,804,112 (fee-lapsed); Purdue 5,801,537, 5,933,015, 6,215,317, 7,040,145; Soiltest 3,784,905; König 3,769,581; CSIRO 4,817,021; Troxler 4,929,885 (capacitance moisture), 10,908,096 & 12,146,842 (microwave); Geisel 6,677,763; Acclima/TDC 6,657,443 (digital TDT); USDA 8,947,102 | Every element of the intended method has expired precedent; strongest invalidity art against '796. |
| Active, on-point — chart | EDG LLC 11,041,796; TransTech 10,161,893; 9,465,061; 9,863,900; 10,324,052; 11,268,922 / 11,680,920 / 12,560,565; 10,330,616 / 11,604,155 / 11,977,040 / 12,411,101 + pending US 2025/0377325; Troxler 8,984,946; 9,880,146 | See §3 charts. |
| Expiring/just expired — verify at PatentCenter | Troxler 7,581,446; 8,011,248; 9,091,627; 9,400,240; 10,145,772; 10,928,376; 11,531,019; 12,181,459 (all 2026-08-30); pending US 2026/0118342 (same family; no meaningful term left); Troxler emulator 7,705,614 / 8,299,808 (2026-10-01) | If confirmed expired, the "two frequencies → moisture and density" claim ('248) and the EM + seismic claims are gone. |
| Adjacent (agricultural) — low risk for a static hand gauge | Deere 10,670,763 (implement-mounted fringing array, depth profile); Veris 9,585,301 / 9,651,536 / 10,080,323 / 10,798,872 / 11,185,009 / 11,067,560 (on-the-go EC + capacitance switching) | Check Veris "same electrodes for EC and capacitance via switching" if architecture (b) time-multiplexes pins between LF resistivity and RF capacitance. Claims not fetched verbatim (UNKNOWN). |
| Irrelevant | All Troxler nuclear-gauge patents (radiation source/detector required) | None. |

## 3. Claim charts for material active patents

Key: **P** element likely present · **A** likely absent · **?** depends on implementation. Architectures (a)–(g) as defined above.

### 3.1 EDG LLC US 11,041,796 — claim 1 (method) / claim 7 (apparatus) — exp. ~2039-01-23 — HIGHEST RISK

| Element (claim 1, verbatim in R3 §2.4) | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|
| Method for testing a porous material at a field site | P | P | P | P | P | P | P |
| Deploying a test apparatus comprising one or more electrodes | P | P | P | P | P | P | P (moisture probe) |
| Providing input electrical signals … that generate response signals received by the electrodes | P | P | P | P | P | P | P |
| **Comparing the response signals to one or more empirically derived correlations for the type of the porous material under test** | P | P | P | P | P | **?** — a pure change-detection algorithm uses no soil-type correlation | P (moisture calibration is an empirical correlation by soil type) |
| Determining one or more parameters therefrom | P | P | P | P | P | P | P |

Dependents narrowing (FACT, paraphrase): 10 kHz–100 MHz RF; complex impedance; coplanar strip with ground electrodes; temperature normalization; penetrating tapered electrodes; four electrodes in a triangle with a center electrode; rubber substrate. Independent claims 13/18 (flexible electrode mat) and 25/28 (template with guides) are avoided by not using a flexible mat and by relying on Purdue '933,015's expired template art.

**Crux and options (INFERENCE):** the crux is "empirically derived correlations for the type of the porous material." A physics-only inversion with no per-soil correlation would avoid it — but PHYSICS.md shows that is 10–18 pcf. Realistic paths: (i) confirm whether the 3.5-year maintenance fee was paid; (ii) pull the file wrapper to see how the examiner allowed cl. 1 over '205/'145/'024; (iii) obtain an invalidity opinion — every element appears in '205 (2005), '024 (2007), '145 (2006), '581 (1973), '021 (1989); (iv) licence. Family: AU 2019212212 B2 and ZA 2020/03943 granted; CA 3082932 pending/unknown; US continuation 17/341,115 abandoned (FACT). Assignee's trademark "ELECTRICAL DENSITY GAUGE" abandoned 2002; no litigation history found (FACT).

### 3.2 TransTech Systems — active claims

**US 10,161,893 (sheathed penetrating pins; exp. 2037-06-27).** Crux: "a portion of each electrode … encapsulated by a non-conducting sheath … located … to transect the surface of the MUT while the electrode pair penetrates." a/d: A (no penetration). b: **A if bare pins**; ? if insulation stops above grade (construction question). c: ? (coaxial TDR rods are normally bare). e/f/g: as b. Also requires "electromagnetic spectrographic signals" (multi-frequency) and computed complex impedance.

**US 11,268,922 cl. 1 / 11,680,920 cl. 1 / 12,560,565 cl. 2 (backer ground plate family; exp. 2039-01-17).** Crux: "a conductive backer ground plate at least partially surrounding the at least two electrodes and separating the at least two electrodes to create an electrically isolated volume proximate to each" ('565 cl. 2 — the broadest; drops "planar," "grounded," "range of frequencies"). a: **P if a grounded guard/shield ring lies between the electrodes**; b/c/e/f: A (pins in soil; keep any ground plane *behind* the template, not between pins); d: ? ; g: A. Design-arounds that are electrically real: driven (non-grounded) guard at electrode potential; ground plane only behind the dielectric substrate; no inter-electrode conductor with open/short/load compensation per expired '024. Anticipation candidates: '736/'497 concentric "guard/ground" elements (1997–2000), CSIRO '021 "shielded from each other by grounded means" (INFERENCE — litigable, not free).

**US 9,465,061 (exp. 2035-06-22).** Cl. 1 crux: "comparing the difference … to a predetermined threshold." Cl. 8: array "non-conductively communicating" + "range of frequencies." a: P/? ; b: A on cl. 8 (galvanic), ? on cl. 1 if the device displays pass/fail against 95 % (a threshold step). Mitigation: output a continuous density; if a pass/fail indicator is displayed, counsel should construe whether that is "determining a characteristic … based upon the compared difference."

**US 9,863,900 (exp. 2036-02-20).** Two offset opposed rectilinear electrode pairs plus a central electrode with Tx/Rx switching. All architectures A unless that exact geometry is used. (Here a geometry change is legitimately sufficient because the geometry *is* the claim.)

**US 10,324,052 (exp. 2034-11-19).** Cl. 1: complex impedance of voxels via linear/planar array + "series and parallel circuit theory to compute … sub-voxels." Cl. 10/20: two electrode subsets differing by ≥ 1 electrode, returns combined. a/b: **P if multi-ring/multi-spacing depth profiling combines configurations** (architecture A5 in SENSOR_ARCHITECTURES); A if a single configuration yields one bulk value. Its parent 9,804,112 lapsed for fees.

**US 12,411,101 cl. 1 / cl. 11 / cl. 18, US 11,977,040 cl. 1, US 11,604,155, US 10,330,616, pending US 2025/0377325 (measurement-circuit family; exp. 2038–2041).** Cl. 11 of '101 (verbatim in R3 §3.2): "apply an excitation signal … receive a response signal … determine a magnitude and phase relationship between a response signal … and **the reference signal**; compute impedance and dielectric properties … apply … to a physical model." Cl. 1/18 and '040 cl. 1 add a separately transmitted reference signal to "a set of magnitude and phase (M/P) detectors" and iterative auto-adjustment of excitation/reference until within detector ranges. Crux: the hardware reference-channel + M/P-detector (AD8302-style) auto-ranging architecture. All architectures: **P if built with an analog gain/phase detector and reference path; arguably A with direct-sampling digital I/Q demodulation against the known excitation** (no "reference signal … to a set of M/P detectors"). This is the second-most important TransTech risk and drives the ELECTRONICS.md recommendation. Pending 2025/0377325 claims are unexamined and can change.

Lower relevance: 10,527,570 (tomography to pick a spectroscopy spot), 10,739,287 (vehicle-mounted), 11,022,594 / 11,592,432 / 11,965,873 (parallel-plate lab container — relevant only to a *lab calibration cell*; claims UNKNOWN verbatim), 9,805,146 (electronic impedance emulator for calibration — relevant if a "check block" is shipped), 11,680,912 (fluid channel).

### 3.3 Troxler US 8,984,946 (exp. 2028-06-02) and US 9,880,146 (exp. 2027-05-15)

| Element | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|
| EM sensor measuring response of construction material to an EM field | P | P | P | P | P | P | P |
| **Acoustic detector detecting response to acoustical energy** (cl. 1; geophone/accelerometer/vibration sensor per dependents) | A | A | A | A | **P** with LWD/Clegg accelerometer; **A** (INFERENCE) with a quasi-static load cell measuring penetration resistance | A | A |
| Calculation function using both signals | — | — | — | — | P | — | — |
| **(cl. 11, paraphrased, NOT verbatim) EM sensor + temperature detector + calculation correcting property values from both** | **P** for any thermistor-corrected gauge | P | P | P | P | ? | P |

Design notes (INFERENCE): for (e) keep the mechanical channel non-acoustic (static load) or defer fusion to June 2028; for all, either obtain cl. 11 verbatim and design (omit fused temperature correction; or wait), or attack validity (temperature correction of soil electrical readings is 1980s–1990s art: Topp-era TDR corrections, Purdue '145 spec, Troxler's own '885). Sister claims in 9,880,146 beyond cl. 1: UNKNOWN.

## 4. Anything that could prevent commercialization

INFERENCE.
1. **EDG LLC '796** — yes, on its face, for every architecture that uses soil-specific empirical calibration (i.e., every architecture that works). Resolution requires counsel: fee status, file wrapper, invalidity analysis, or a licence from a small Nevada LLC whose only product partner appears to be Humboldt.
2. **Troxler '946 cl. 11** — potentially, for the temperature-corrected gauge, until June 2028. Resolution: verbatim claim, then design or wait.
3. **TransTech '101 cl. 11** — for an analog reference-channel front end; the digital architecture is a real alternative but needs construction of "reference signal."
4. Everything else is avoidable with non-cosmetic design choices already adopted in SENSOR_ARCHITECTURES.md §4.

## 5. Expired prior art to anchor a defensive position

- Two-observable electrical → w and ρ_d with soil-specific constants: Purdue '145 (2006), '537/'015/'317 (1998–2001), ASTM D6780 (2002–).
- RF impedance R and C at pins → wet density and water weight: EDG '205 (2005).
- Multi-frequency impedance spectroscopy + trained empirical/ANN model + depth and compaction corrections + open/short/load compensation: TransTech '024 (2007), '736/'497/'771 (1999–2004).
- Two or more frequencies RF–microwave → calibration curve → moisture and density: Troxler '248 (2011; expired 2026-08-30 pending verification).
- Electrical dry-unit-weight with two-reference-soil calibration: König '581 (1973). Fringing-field surface capacitor: Soiltest '905 (1974). Shielded plate RF moisture + explicit density confounding: CSIRO '021 (1989). Complex dielectric material ID: Georgetown 4,433,286 (1984). Frequency-scanning capaciflector: NASA 5,521,515 (1996).

## 6. Actions for counsel (priority order)

1. PatentCenter: maintenance-fee status of 11,041,796; confirm expiration (PTA/terminal disclaimers) of 8,011,248, 7,581,446, 12,181,459 and the Troxler 2005 family; assignment records for '796 and the "Nicer Holdings Ltd" entry on 9,880,146.
2. Obtain verbatim claims: 8,984,946 cl. 11; 9,880,146 all independents; US 2026/0118342; TransTech 11,022,594.
3. File wrapper of '796 (reasons for allowance over '205/'145/'024).
4. PACER: disposition of InstroTek v. TransTech 5:21-cv-265.
5. Claim construction memo on '101 "reference signal" versus digital I/Q demodulation; '061 "predetermined threshold" versus pass/fail display; '565 "separating … isolated volume" versus a ground plane behind the substrate.
6. Search not performed here (UNKNOWN): Zorn/Kessler LWD patents (architecture e), photogrammetric hole-volume patents (architecture g), Acclima post-2010 TDR timing patents (architecture c), non-US filings by TransTech/Troxler beyond the '796 family.
