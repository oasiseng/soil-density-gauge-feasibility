# SENSOR ARCHITECTURES — Eight physically distinct ways to interrogate a compacted lift, evaluated and ranked

**Labels:** FACT · INFERENCE · ASSUMPTION · UNKNOWN. Patent references point to `PATENT_LANDSCAPE.md`; physics to `PHYSICS.md`. The user asked us to think past the Terzaghi-era framing, so the list includes architectures that change *what is measured*, not just how.

---

## 0. Framing: what does the customer actually need to know?

FACT. Specifications require ≥ 90–102 % of Proctor maximum dry density and (in ~half the states) a moisture window (Hassani et al. 2017). Density is a *proxy*: the owner wants a lift that will not settle, rut, or lose strength when wet. Several agencies already accept stiffness/modulus (LWD: Indiana, Minnesota, Maryland; DCP: Indiana) and intelligent compaction as process control; FHWA 2024 found dry density "very weak correlations" with roller ICMVs.

INFERENCE. A sensor architecture can therefore aim at one of three targets: (A) **absolute ρ_d and w** to replace the nuclear gauge under D7830/D6938-type acceptance; (B) **relative compaction growth** (did this lift stop densifying?) as process control; (C) **a different acceptance quantity** (modulus, penetration resistance) that the market is already drifting toward. The brief's product is (A). The physics (PHYSICS.md §3) says (A) is conditionally identifiable at best. We evaluate all architectures against (A), and note which ones enable (B) or (C).

## 1. Common evaluation criteria

Effective volume and depth; repeatability; contact sensitivity; manufacturing cost; field durability; operator sensitivity; patent risk; calibration burden; and — added because it dominates — **which confounders it can measure or cancel**. Scores 1 (poor) – 5 (excellent) are INFERENCE.

## 2. The architectures

### A1. Surface planar fringing-field ring array, multi-frequency (SDG-like, non-contact or contact)

Concentric or segmented electrodes on an insulating puck placed on the lift; complex impedance 100 kHz–50 MHz.
- Volume/depth: fringing field penetration ∝ electrode spacing; a 280 mm puck samples ≈ 0.003 m³ to ≈ 50–60 mm (INFERENCE from D7830 §6.10 volume) — a fraction of a 200–300 mm lift, and heavily weighted to the top 20 mm.
- Repeatability: D7830 Table 2 (2014(2021)e1 text) shows dry-density SD 62–80 kg/m³ (3.9–5.0 pcf) and wet-density SD 84–104 kg/m³ (5.2–6.5 pcf) on sand, 6–14 kg/m³ on CL (FACT).
- Contact: worst of all options — a 1 mm air gap or loose surface crust exceeds the whole density signature (PHYSICS §2.7).
- Cost: lowest (PCB electrodes, one puck). Durability: good. Operator: seating, rocking, hand proximity.
- Patent risk: highest — TransTech backer-plate family ('922/'920/'565 cl. 2 issued Feb 2026), '061 non-conductive coupling, '900 geometry; EDG '796 cl. 1/7 reads on it too.
- Calibration: 13 index inputs + 3–5 offset tests in practice (SDG manual).
- Confounders cancelled: none; temperature via IR surface only.
- **Score: volume 1, depth 1, repeatability 2, contact 1, cost 5, durability 4, operator 2, patent 1, calibration 1. Total 18/45.**

### A2. Penetrating 4-electrode (Wenner/dipole-dipole) pin array with swept impedance and inserted thermistor

Four (or more) steel pins on a rigid spring-loaded template, driven to a fixed depth stop; current injected on outer pair, voltage on inner pair (removes contact impedance from the in-phase part); sweep 10 kHz–50 MHz; thermistor in one pin.
- Volume/depth: pins 150–200 mm long at 100–150 mm spacing interrogate roughly 0.004–0.008 m³ to ≈ 0.5·a below the tips region — i.e., most of a lift (INFERENCE from Wenner depth-of-investigation ≈ 0.11–0.17 L).
- Repeatability: cell-constant repeatability with a rigid template and depth stops can be ≈ 0.5 % (ASSUMPTION; hand-driven EDG pins ≈ 2 %); electronics-floor MC gives 3.3–8.4 pcf with T ±1 °C, 2.5–4.2 with excellent electronics (`results/electronics_mc.csv`).
- Contact: 4E removes series contact resistance; capacitive coupling still corrupts phase above ~1 MHz (GJI 2026), so permittivity extraction remains contact-sensitive.
- Cost: low (pins, template, one AFE). Durability: pins bend/wear in aggregate; sheathed pins would enter TransTech '893.
- Operator: must drive 4 pins fully; gravel refusals.
- Patent risk: low-moderate — sits on expired '205/'745/'145/'581/'024; residual EDG '796 cl. 1/7 (validity fight or license), Troxler '946 cl. 11 if temperature-fused (to June 2028), '101 cl. 11 if an analog reference-channel M/P detector is used.
- Calibration: project-specific Proctor-mold electrical calibration (EDGe-style) is the minimum; temperature measured in situ.
- Confounders cancelled: bulk temperature (measured), contact resistance (4E). Not: pore EC, clay, ε_s.
- **Score: volume 3, depth 4, repeatability 3, contact 3, cost 4, durability 3, operator 3, patent 3, calibration 2. Total 28/45.**

### A3. Coaxial / TDR penetrating probe (Purdue-type, GHz)

Central spike plus 3–4 peripheral spikes forming a coaxial line; TDR yields K_a (travel time) and EC_b (long-time attenuation).
- Volume/depth: full spike length (150–200 mm); sensitivity concentrated within a few rod diameters (Knight 1992).
- Repeatability: K_a ~1–2 %; MDI field record poor on aggregate (7–25 pcf) due to mold-vs-field representativeness (NJDOT 2007, Vermont 2007).
- Contact: air gaps around rods bias K_a; fat clays attenuate the second reflection (Rathje 2006).
- Cost: TDR electronics at sub-100 ps timing are the expensive part; commodity true-TDR probes (Acclima TDR-315N, $322) show it is achievable at scale (FACT) — a coaxial adaptor could re-use such a module (INFERENCE).
- Durability: rods bend in aggregate; template removal problems (NJDOT).
- Operator: 15–30 min per test historically (Purdue), driven by the mold step; one-step method reduces it.
- Patent risk: lowest — Purdue family fully expired, ASTM D6780 public; avoid sheaths at the surface ('893).
- Calibration: a, b, c, d from 3–4 mold tests (≥ 24 h) per soil; f, g for pore-water adjustment.
- Confounders cancelled: none inherently; the high frequency (≈ 1 GHz) minimizes Maxwell-Wagner and salinity leakage into K_a — the cleanest permittivity of any option (FACT: Kelleners recommends > 500 MHz).
- **Score: volume 3, depth 4, repeatability 3, contact 3, cost 3, durability 2, operator 2, patent 5, calibration 2. Total 27/45.**

### A4. Single-frequency RF capacitance plate/guarded electrode (1970s Soiltest-type)

One frequency (e.g., 50–100 MHz) capacitance between guarded plates on the surface.
- Cannot separate θ from ρ_d (the two-unknown problem stated by CSIRO in 1985; FACT); technically dominated by A1. Included for completeness and because its prior art ('905, '021) is useful for invalidity.
- **Score: 14/45. Not viable for target (A).**

### A5. Multi-depth / multi-spacing electrode array with tomographic inversion

Several pin pairs at graded spacings or depths to obtain depth-resolved σ(z), ε(z).
- Adds information about *layering* (top-crust vs lift core), which is real and useful for rejecting bad placements; adds no new information about the ρ_d–θ–σ_w–ε_s degeneracy at any depth (PHYSICS §3).
- Patent risk: walks directly into TransTech '052 (sub-voxel/series-parallel decomposition, two-subset tomography) and '893 if sheathed; Deere/Veris agricultural depth-profile claims are low risk for a static gauge.
- Cost/complexity: highest electronics (switch matrix), most operator time.
- **Score: 22/45. A diagnostic add-on, not a primary architecture.**

### A6. Hybrid: impedance for moisture + mechanical measurement for density (the "digital drive cylinder" or "sand-cone-free volumeter")

Rethink the split: electrical methods are good at *water content* (±1 point with soil calibration; FACT) and poor at density; mechanical methods are good at *wet density* and slow at water content. Architecture: a small (≈ 1–2 L) known-volume core or a precise excavation-volume measurement (e.g., a structured-light/photogrammetry hole-volume scan — FHWA/Arkansas 2024 phone photogrammetry reached "within four pcf", research-stage FACT), a field scale for wet mass, and a low-cost 4-pin or TDR moisture probe pushed into the excavated soil or the hole wall for w.
- Volume/depth: whatever is excavated (ASTM D2937 drive cylinder ≥ 850 cm³; sand cone 1.4–2.8 L).
- Repeatability: drive-cylinder field SD 2–2.9 pcf, operator dependent (ASTM D2937 FACT); hole-volume scan repeatability UNKNOWN — the key unknown for this pivot.
- Contact: moisture probe in a bagged/loose sample — soil-specific but no density coupling because ρ of the loose sample can be measured directly (mass/volume of the sample cup). This breaks the ρ_d–θ circularity: the probe reads θ of a sample whose bulk density is *known*, so w follows.
- Cost: low-moderate (scale, cup/cylinder, probe, phone camera). Durability: good. Operator: destructive test, 10–15 min, gravel limits.
- Patent risk: low (D2937/D1556 public; TDR expired; Purdue '537 mold-cell expired); photogrammetric volume — UNKNOWN, search not performed.
- Calibration: moisture probe soil-family calibration only; density needs none.
- **Score: volume 4, depth 3, repeatability 3, contact 4, cost 4, durability 4, operator 2, patent 4, calibration 4. Total 32/45. Best route to an honest absolute ρ_d and w at $999 — but it is not the product in the brief (it is slower and destructive).**

### A7. Fixed-electrode relative compaction meter ("did it stop densifying?")

Leave a small 4-pin electrode set in the lift (or re-seat in the same pin holes) and measure impedance after each roller pass; report *change* only. All soil constants (σ_w, clay, ε_s, α), temperature (if passes are minutes apart) and cell constant cancel to first order, so the ORACLE row of the identifiability table applies: 0.2–0.4 pcf-equivalent relative resolution on sands, 1–1.6 on lean clay, 1–3.4 on fat clay (INFERENCE). Combined with a roller pass count this yields a compaction growth curve; the lift is "done" when Δ per pass is below a threshold.
- Volume/depth: as A2.
- Repeatability: excellent for change detection; the EDG/SDG "banding" failure (ERDC) was in *absolute* readings across soils, not same-spot change — UNKNOWN whether same-spot change is as clean in practice as the model suggests (pin re-seating, water redistribution under rolling); this is a V0 experiment item.
- Patent risk: low-moderate — EDG '796 still reads on "empirically derived correlations" if a correlation is used; a pure change-detection algorithm without soil-type correlation arguably avoids cl. 1; Troxler '946 if fused with roller accelerometer data (until 2028).
- Calibration: none for the change signal; absolute value is not reported.
- Market: this is a *contractor* process-control tool (like IC), not an *acceptance* tool; it competes with pass-count and IC systems, at a far lower price point.
- **Score: volume 3, depth 4, repeatability 5, contact 3, cost 5, durability 3, operator 3, patent 3, calibration 5. Total 34/45 for target (B); 0 for target (A).**

### A8. Electro-mechanical hybrid: impedance moisture + drop-mass stiffness (mini-LWD) in one handheld

A 5–10 kg drop mass on a 150–200 mm plate with an accelerometer (LWD principle, ASTM E2835) plus a 4-pin moisture reading. Reports modulus E_LWD and w; density is *not* claimed. An Arduino-class LWD kit has been built for ≈ $180 with results comparable to a Zorn ZFG 3000 (MDPI Sensors 2023, FACT).
- Volume/depth: ≈ 1–1.5 plate diameters (FACT for LWD).
- Repeatability: LWD modulus CoV ≈ 10–20 % is typical (ASSUMPTION from LWD literature; not verified here); modulus is moisture-sensitive, which is exactly why the moisture reading is paired.
- Patent risk: **Troxler '946 cl. 1 (EM + acoustic/accelerometer detector + fused calculation) is active until 2028-06-02 and reads on this hybrid** unless the mechanical channel is quasi-static (load cell) or the two readings are kept computationally separate; Troxler's broader seismic family expired 2026-08-30 (verify). Zorn/Kessler LWD patents: UNKNOWN, not searched.
- Calibration: modulus target from Proctor-mold LWD (Maryland method) or agency spec; moisture soil-family.
- Market: aligned with where agencies are moving (LWD/DCP/IC specs); cannot be sold as a D7830/D6938 replacement.
- **Score: 30/45 for target (C).**

## 3. Ranking

| Rank | Architecture | Target it serves | Score | One-line verdict |
|---|---|---|---|---|
| 1 | A7 fixed-electrode relative compaction meter | (B) process control | 34 | Only architecture where the physics is clean (soil constants cancel); not an acceptance gauge |
| 2 | A6 electrical moisture + mechanical density | (A) absolute, destructive | 32 | Honest absolute ρ_d and w at low cost; slower than nuclear; not the brief's product |
| 3 | A8 mini-LWD + impedance moisture | (C) modulus acceptance | 30 | Rides the agency trend; Troxler '946 hazard until 2028 |
| 4 | A2 rigid 4-pin swept impedance + thermistor | (A) absolute, non-destructive | 28 | Best *electrical* route to (A); still 3–8 pcf under field drift per PHYSICS §5 |
| 5 | A3 coaxial TDR probe | (A) | 27 | Cleanest permittivity, cleanest IP, worst ergonomics/cost |
| 6 | A5 multi-depth tomographic array | diagnostic | 22 | Adds layering information, not density information; patent-dense |
| 7 | A1 surface ring array (SDG-like) | (A) | 18 | Shallow, contact-limited, patent-dense; already tried commercially |
| 8 | A4 single-frequency capacitance plate | — | 14 | Cannot separate water from density |

INFERENCE. For the product **as specified in the brief (A, non-destructive electrical, $999)** the best architecture is A2, and PHYSICS.md shows A2 cannot reach the ≤ 1–1.5 pcf total error that VALIDATION_PLAN.md shows is needed for a useful pass/fail decision, except under an ORACLE-like calibration no field procedure provides. The architectures that score higher do so by changing the product: A7 stops claiming density, A6 stops being non-destructive, A8 stops claiming density and changes the acceptance quantity.

## 4. "Do not copy" check

None of A2/A6/A7/A8 reproduce a claimed implementation: A2 uses bare pins (avoids '893), no grounded separator plate (avoids '565), galvanic contact (avoids '061 cl. 8), a single electrode configuration reported as one bulk value (avoids '052), and a digital I/Q front end (arguably avoids '101). The residual EDG '796 exposure is a claim-breadth problem that no geometry change resolves — see PATENT_LANDSCAPE.md §4.

## 5. What a physical test must establish for the top electrical candidate (A2)

1. Cell-constant repeatability of a spring-loaded rigid pin template in compacted fill: < 0.5 % (else the 4E advantage is lost).
2. Same-spot relative resolution across roller passes (tests A7 at the same time).
3. Temperature: inserted-thermistor bulk reading vs IR surface reading on a sunny day; resulting ρ_d shift.
4. Pore-water EC drift: irrigate the calibrated test bed with water of 2× and 0.5× EC and re-measure at unchanged density (the degeneracy pairs in PHYSICS §3.1).
5. Borrow variability: ±3 % fines blend at unchanged ρ_d and w.
Pass/fail thresholds for these are in EXPERIMENT_V0.md.
