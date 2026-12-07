# Study 3 (`fable2`): stop sensing density, measure the ratio

*2026-12-07. A third pass at the brief, with one constraint relaxed: the device does not have to be electrical or non-destructive. It has to tell a homeowner or engineer whether a lift meets "95 % of Proctor," cheaply and defensibly.*

Labels follow the repository: **FACT** (sourced), **INFERENCE**, **ASSUMPTION**, **UNKNOWN**.

## Verdict

**C — PIVOT, with a one-day, roughly $150 bench test before anything else.**

Studies 1 and 2 are right: no cheap sensor reads dry density without a soil-specific calibration. This study does not overturn that. It sidesteps it. The acceptance number is a *ratio* (in-place density ÷ reference density of the same soil), and a ratio can be measured directly, with the calibration burden that killed the electrical gauge turned into the measurement itself.

The proposed instrument is a steel tube, a drop hammer and a depth gauge:

> **Relative compaction = (height the soil recompacts to in the tube) ÷ (length of the soil column the tube cut out of the ground).**

No scale, no oven, no lab Proctor, no soil model, no electronics. Modelled accuracy is about 1.3 % RC per test (≈ 1.6 pcf-equivalent) and about 0.9 % for the mean of three, with most errors falling on the safe side. None of this has been measured by this study. The bench test in §9 decides it.

This is not new physics. It is two old methods (Ontario 1968, Hilf 1959) combined and stripped down. That is a strength: the principle already has field data behind it.

![The tube test in three steps](analysis/figures/fig1_tube_test.png)

## 1. Why a ratio escapes the identifiability problem

- **FACT.** Electrical, thermal and impact signals respond to density only through soil-specific constants, so density is recoverable only with project calibration against a reference test (`SYNTHESIS.md` §1).
- **INFERENCE.** Any indirect sensor inherits this. The exception is gamma attenuation, whose mass attenuation coefficient barely depends on soil type (§7.3).
- **INFERENCE.** Relative compaction, RC = ρ_d,field / ρ_d,max, needs two things from the *same* soil: how much solid is in a unit volume in place, and how much the reference hammer packs into a unit volume. If the same solids are used for both, in the same cross-section, then RC = V_compacted / V_in-place = h / H. Mass, water content, grain density, mineralogy, salinity and temperature all cancel exactly. There is nothing to calibrate.

## 2. The method

Apparatus: a thin-wall steel tube (4.000 in. bore, about 6 in. long, outside-bevelled cutting edge), a drive cap, a base plate with clamp sleeve, a sleeve-guided drop hammer (5.5 lbf × 12 in. for standard effort, 10 lbf × 18 in. for modified), a full-face seating foot, and a depth gauge reading 0.1 mm.

1. Scrape the test spot flat. Drive the tube about 4.5 in. Read penetration **P** (prepared surface to cutting edge) and, after digging out the tube and trimming the bottom flush, core length **L**. Take **H = max(L, P)**. Record L/P as a sampling-quality flag.
2. Empty all the soil into a pan. Break it up. Recompact it in the same tube on the base plate, in equal layers with the reference blows (3 × 25 standard, 5 × 25 modified). Seat the foot and read height **h₀**.
3. Empty, mix in one measured spoonful of water, recompact, read **h₁**. If h fell, add another spoonful and repeat. If h rose, the soil was at or wet of optimum: dry it a little instead. Stop when the lowest reading has a higher reading on each side.
4. **RC = h_min / H.** h₀ / H is the D5080 "C value" (field effort versus lab effort at field moisture).

Why each choice:

- **Same tube for sampling and compaction.** Cross-section cancels; only lengths matter. A 0.3 mm reading error on 116 mm is 0.26 %.
- **Constant dry mass.** Water added, lost or evaporated does not enter the result. This removes the moisture-loss error that the Hong Kong Hilf study had to correct for (§3).
- **H = max(L, P).** If driving compresses the plug (L < P), the solids came from a column P long. If the plug heaves (L > P), extra soil may have entered. Taking the larger is the conservative reading in both cases. (INFERENCE; to be tested.)
- **Water steps instead of judgment.** The 1968 method relied on an inspector judging optimum moisture by feel. Bracketing the minimum replaces that with a rule a phone can enforce.

Error directions (INFERENCE):

| Error | Effect on reported RC |
|---|---|
| Solids spilled during handling | Low (safe) |
| Tube under-fills or loosens soil while driving | Low (safe) |
| Reusing soil raises lab density (crushing, better mixing) | Low (safe) |
| Minimum picked from noisy readings | Low (safe) |
| Seating foot rides on high spots | High (unsafe), about 0.2 % |
| Minimum not bracketed (too few water steps) | High (unsafe) |
| Extra soil squeezed into the tube, undetected | High (unsafe) |
| **Hammer energy under-delivered (short drops, soft base, miscounted blows)** | **High (unsafe): the main risk** |

## 3. Prior art: this has worked before

- **FACT.** Ontario's Department of Highways published "The constant dry weight method — a no-weighing field compaction test" in 1968 (D.H.O. Report 141). [Catalogue record](https://libcat.library.tamu.edu/Record/in00000591116/Description)
- **FACT.** Vermont evaluated it in 1981. Hole volume came from a sand cone; all the excavated soil was compacted into a Proctor mold and its volume read with a dipstick; percent compaction was compacted volume ÷ hole volume; no moisture test; about 10 minutes on site. On 127 side-by-side tests across five soils the difference from Proctor-based compaction had SD 1.2–1.7 %. Paired Proctor tests differed from *each other* with SD 1.8 % (206 pairs). In production use, 595 CDW tests averaged 94.2 % (SD 3.4) against 791 Proctor tests at 94.3 % (SD 3.7). Limits noted: needs an experienced inspector to judge optimum moisture; mostly granular soils; clays untested. [Vermont AOT Report 81-3](https://resources.vtrans.vermont.gov/documents/archivedresearch/1981%20-%2003%20(OCR)%20An%20Evaluation%20of%20the%20Constant%20Dry%20Weight%20Compaction%20Method.pdf)
- **FACT.** ASTM D5080-20 (Hilf's rapid method) is an active standard. It gives percent compaction from wet densities of three specimens of the same soil taken from the in-place density test, without knowing water content, usually within 1–2 h. It lists D2937 (drive cylinder) among its in-place methods and is normally used on soils with more than 15 % fines. [ASTM D5080-20](https://store.astm.org/d5080-20.html), [preview](https://cdn.standards.iteh.ai/samples/106626/6ffcf3e5bbd946daba101256f7497f3a/ASTM-D5080-20.pdf)
- **FACT.** Hong Kong's GEO ran 271 paired results at 40 sites: Hilf minus conventional RC averaged +0.32 % with SD 2.22 %; 84 % within ±3 %; about 2 h per test; water loss during handling was a named error source. [GEO Report 373](https://www.cedd.gov.hk/filemanager/eng/content_1034/er373.pdf)
- **INFERENCE.** Same-soil ratio methods agree with conventional testing about as well as conventional testing agrees with itself. They fell out of use because they need labour and judgment on site, and a technician with a nuclear gauge was faster. For a homeowner the labour is free and the gauge is unavailable.

## 4. What is new here

Each element is individually old. The combination below was not found in the sources checked (novelty **UNKNOWN**; no patent search was done):

1. The drive tube *is* the mold, so the result is a ratio of two lengths with no sand cone, scale or dipstick calibration.
2. Hilf-style water bracketing applied to the constant-dry-mass form, which removes both the "feel" requirement and the moisture-loss error.
3. The H = max(L, P) rule and L/P flag for sampling disturbance.
4. Software in place of the trained inspector (§8).

## 5. Expected accuracy (model, not data)

`analysis/tube_mc.py` simulates the full procedure on three synthetic soils, with sampling error, compaction repeatability, operator energy error, gauge and seating error, solids loss, soil-reuse gain and imperfect water steps. All magnitudes are **ASSUMPTION**, chosen to bracket these **FACT** anchors: D698 single-operator SD of maximum density 0.4–0.5 pcf and D1557 0.9 pcf (`studies/fable/research/R1_astm_standards_research.md`); D2937 adjacent-test SD 1.9–2.9 pcf wet density, which includes real spatial variation ([D2937 text](https://softbank.iust.ac.ir/Railway/Codes/ASTM-standard/ASTM_2004_Standards/ASTM%202004%20PART%20IB/ASTM%202004%20Volume%2004.08%20Soil%20and%20Rock%20(I)%20D%20420%20-%20D%205611/D%202937%20-%2000%20%20_RDI5MZC_.pdf)); a drive cylinder biased toward under-reading density ([ASTM STP 15274S](https://store.astm.org/stp15274s.html)).

| Scenario | Bias, % RC | SD, % RC | RMSE, % RC | RMSE, pcf-eq. at 120 pcf |
|---|---|---|---|---|
| Optimistic | −0.2 to −0.3 | 0.7 | 0.7–0.8 | 0.9 |
| Central | −0.5 to −0.6 | 1.2 | 1.3 | 1.6 |
| Pessimistic | −1.1 to −1.2 | 1.8 | 2.1–2.2 | 2.5–2.6 |

About 3.6 recompactions per test on average. Averaging three tests at one spot brings the central RMSE to 0.9 % RC (SD 0.7 %, bias −0.5 to −0.6 %). Sources: `analysis/results/tube_error_budget.csv`, `replicate_stats.csv`.

Pass/fail at a 95 % specification, lean clay, no guard band, same lift population as `studies/fable` (`analysis/results/decision_rates.csv`):

| Method | Deficient lift passed | Adequate lift failed | Badly deficient (< 93 %) passed |
|---|---|---|---|
| One tube test, central | 9 % | 19 % | 0.6 % |
| Three tube tests averaged, central | 4 % | 15 % | 0.0 % |
| Three tube tests, pessimistic | 3 % | 30 % | 0.0 % |
| Three tube tests, hammer energy 15 % low | 12 % | 5 % | 0.0 % |
| Gauge + lab Proctor, best case (0.6 + 0.8 pcf) | 13 % | 7 % | 0.1 % |
| Gauge + lab Proctor, typical (0.8 + 1.4 pcf) | 20 % | 12 % | 2.4 % |
| Gauge + mismatched Proctor (0.8 + 2.5 pcf) | 27 % | 19 % | 9.9 % |

![Simulated decision errors](analysis/figures/fig2_decision_errors.png)

**INFERENCE.** The comparison that matters is total error in RC, not gauge repeatability. A nuclear gauge repeats to 0.3–0.5 pcf, but the Proctor it is divided by carries 0.6–1.4 pcf between labs (FACT, D698) plus whatever mismatch exists between the Proctor sample and the soil under the gauge (ASSUMPTION, 0–2 pcf). The tube test has a noisier numerator and no reference mismatch at all. In this model the two land in the same band, and the tube test errs toward failing good work, which costs a re-roll and a re-test, not a settled slab.

**INFERENCE.** Because a test costs time, not money, the sensible unit is three or more tests per lift, with a rule such as "mean ≥ 95 % and none below 92 %."

## 6. Where it does not work

- **FACT.** D2937 excludes soils with appreciable particles over 4.75 mm, organic or friable soils, very hard soils the tube cannot penetrate, and soft, saturated or non-cohesive soils that deform or will not stay in the tube. Gravelly fill and crushed base are out of scope.
- **FACT.** D698 says not to reuse previously compacted soil, and that free-draining soils may not give a well-defined maximum. [D698-12(2021)](https://store.astm.org/d0698-12r21.html) The tube test reuses soil by design, so it is not a D698 test.
- **UNKNOWN: clean sand.** Florida fill is often clean fine sand: little cohesion to hold a core, a flat compaction curve, and outside D5080's normal >15 % fines range. The model treats a flat curve as benign (the minimum barely moves), but core retention and driving disturbance in dense sand are untested. This is the first thing the bench test must answer.
- **UNKNOWN: stiff clay.** Breaking up, wetting and extruding plastic clay is slow, and water needs time to distribute.
- **INFERENCE.** It tests the top 4–5 in. of a lift. Deeper lifts need a test per lift, as with any spot method.

## 7. Add-ons and other physics examined

### 7.1 Absolute numbers when a report needs pcf and moisture

Add a 0.1 g kitchen scale and a microwave. Wet density is core mass ÷ tube volume (D2937); water content by microwave is an existing ASTM method (D4643). This also enables a strictly standards-based mode: D2937 in-place density plus D5080 specimens from fresh adjacent soil. Run both modes on the same spot and they check each other.

### 7.2 A Boyle's-law cap: oven-free moisture and dry density in a minute

- **FACT.** Germany's rapid water-content standard includes an air-pycnometer method (DIN 18121-2 §7). [DIN contents](https://www.din.de/de/mitwirken/normenausschuesse/nabau/veroeffentlichungen/wdc-beuth:din21:325812079/toc-3178415/download) A commercial 1-litre unit takes cylinder samples and reports water content, wet and dry density and air content; its water content shifts 0.25 points per 0.01 g/cm³ error in assumed grain density. [Manual](https://www.testing.de/sites/default/files/content/product_page/pdf/3.7306-operation-manual-1-air-pycnometer-v6-en.pdf)
- **INFERENCE.** A sealed cap on the tube with a small reference chamber, a hand pump and a MEMS pressure sensor does the same job. Air volume from pressure equalisation, plus one weighing and the grain specific gravity, gives air voids, water content and dry density with no drying.
- **Model** (`analysis/pycnometer_budget.py`): dry density SD 0.5–0.9 pcf and water content SD 0.3–0.9 points, limited by grain specific gravity, not the sensor. Good for quartz sand (Gs ≈ 2.65); for clays Gs should be measured once per source.
- **FACT.** Air voids alone is not a substitute criterion. Montana's 10 % air-voids method does not control moisture, some soils pass it and fail 95 % Proctor, A-3 sand did not reach 10 % at standard effort, and no other state uses it. [Montana DOT report](https://rosap.ntl.bts.gov/view/dot/37024/dot_37024_DS1.pdf)

### 7.3 The one non-destructive physics that works: low-activity gamma

- **FACT.** Troxler's EGauge 4590 uses a low-activity Cs-137 source, is exempt from radioactive-materials licensing in the US, follows ASTM D8167, and reports 0.4 lb/ft³ repeatability. [Troxler](https://troxlerlabs.com/?p=1721), [announcement](https://dev.troxlerlabs.com/wp-content/uploads/2022/10/PB45901810_EGauge_ASTM_Product_Announcement.pdf)
- **Model** (`analysis/gamma_counting.py`, unscattered counts only): a 90 µCi source and a 50 mm scintillator give about 0.5 pcf in 60 s through 20 cm of soil, consistent with that figure; 10 µCi needs about 4 min for 0.7 pcf.
- **INFERENCE.** Signal is not the constraint. Regulation, distribution licensing and low volume are. This is an engineer's instrument at instrument prices, not a $100 homeowner kit, and it still needs a Proctor and a moisture reading. How the exemption was obtained and whether a new entrant could repeat it: **UNKNOWN**.

### 7.4 Considered and dropped

- **Cosmic-ray muons:** about 1 per cm² per minute; a 1 % density change in a 30 cm lift shifts the flux far below what any practical count can resolve.
- **Natural potassium-40 as a source:** unregulated, but about 1,700 photons/s per kg of KCl, swamped by the soil's own potassium.
- **Density from acoustic impedance ÷ wave speed:** first-principles and calibration-free on paper, but surface coupling and near-surface gradients make a 1 % impedance measurement implausible. Untested; low prior.

## 8. Kit, cost and what software does

**ASSUMPTION (order of magnitude, not quotes):** tube, cap, base and sleeve $40–70; guided hammer $25–50; depth gauge $15–25; seating foot, pan, spoon $10. Roughly **$100–150 in parts**, or a loaner kit. The optional scale adds about $25 and the pressure cap perhaps $20–40.

**FACT.** A field compaction test typically costs $75–150 plus $200–500 for the technician's visit. [HomeAdvisor](https://cost-guide-ssr.homeadvisor.com/cost/architects-and-engineers/geotechnical-report) Florida jurisdictions do ask for it on house pads: Polk County's checklist calls for fill tested to 95 % of modified Proctor in lifts of 12 in. or less, and Ocala's requires a density test over 2 ft of fill. [Polk](https://pcba2-production.squarespace.com/s/Polk-County-Inspectors-Checklist-2018.pdf), [Ocala](https://ocalafl.gov/home/showpublisheddocument/488/637545375430800000)

What AI contributes is not physics. It replaces the trained inspector:

- Walks the user through the steps and enforces the bracketing rule.
- Counts blows from the phone microphone and checks drop cadence, the one unsafe failure mode (§2).
- Reads the depth gauge from photos, timestamps and geotags everything, and keeps the video.
- Flags implausible results: L/P out of range, a curve that never turns, RC far above 100 %.
- Produces a record an engineer can review remotely and seal if satisfied.

## 9. The bench test that decides it (≈ $150, 1–2 days)

Build known states, then test them blind.

- **Truth:** compact soil into a rigid box or 5-gallon bucket in weighed layers to a known volume. Oven moisture. Separate D698 or D1557 Proctor on the same batch for the reference maximum.
- **Soils:** the local clean fill sand first; then a silty or clayey sand; then a lean clay.
- **States:** about 90, 95 and 100 % RC, each at roughly optimum −3, optimum and optimum +2. Three tube tests per state. About 27 tests per soil.
- **Also record:** L/P, sand retention failures, time per test, and a deliberate low-energy run (20 blows instead of 25) to measure the unsafe direction.

Pre-registered gates, per soil:

| Question | Kill if | Strong support if |
|---|---|---|
| Bias versus box truth | \|bias\| > 2 % RC, or any positive bias > 1 % | \|bias\| ≤ 1 %, not positive |
| Single-test SD | > 2.5 % RC | ≤ 1.5 % RC |
| Cores retained intact (clean sand) | < 80 % | ≥ 95 % |
| L/P flag catches bad cores | misses > 1 in 5 tests that are off by > 3 % | catches ≥ 9 in 10 |
| Minimum found within 5 recompactions | < 80 % | ≥ 95 % |
| 20 % fewer blows shifts RC by | > 2 % | ≤ 1 % |

If clean sand fails on retention, retest with a sand-cone or water-balloon hole in place of the tube (the 1968 form) before abandoning the soil class. A field phase (≥ 30 pairs per soil against nuclear gauge or sand cone with lab Proctor, per `studies/fable/docs/VALIDATION_PLAN.md`) follows only if the bench passes.

## 10. What is still unknown

- Whether a building official will accept an owner-run test reviewed by an engineer. This is the same gate that stopped the electrical gauges, though here the measurement is direct and traceable to existing methods. **UNKNOWN.** Suggested route: a pilot with one building department, tube tests run beside the normal testing agency.
- Patent position. The core is 1959–1968 public art, which helps freedom to operate and hurts patentability. Active claims on drive samplers, compaction kits or app-guided testing were not searched. **UNKNOWN.** For counsel.
- Whether soil reuse is conservative in every soil. **ASSUMPTION** here.
- Never describe this as ASTM approved. The tube-ratio mode is not an ASTM test method; the scale-based mode in §7.1 follows D2937 and D5080 only if their apparatus tolerances are met.

## 11. Strongest argument against this verdict

It is slower than a gauge and physical work: three to four rounds of hammer blows per test. Homeowners will cut corners exactly where it is unsafe, on hammer energy. The reference standard forbids reusing soil. Drive cylinders are the least trusted of the direct methods and may simply not hold Florida sand. The 1968 method had state-agency backing and still disappeared. And the real price of a compaction test is the engineer's liability, which no kit removes.

Why C anyway: every one of those objections is settled by a one-day test with parts from a hardware store, the principle already has 127 side-by-side tests and 271 field pairs behind it, the dominant failure directions are safe, and unlike every route in studies 1 and 2 there is no soil model to transfer.

## Reproduce

```bash
cd studies/fable2/analysis && pip install -r requirements.txt && python run_all.py   # about 2 minutes
```
