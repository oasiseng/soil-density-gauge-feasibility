# Calibration strategy

## Calibration is part of the product

An inexpensive sensor that requires expensive, repeated soil-model creation is not an inexpensive measurement system. The commercial unit is:

\[
hardware + fixture + reference\ tests + calibration\ software + qualified\ operator + uncertainty\ policy.
\]

## Strategy comparison

| Strategy | What it can correct | What it cannot establish | Evidence assessment | Commercial effect |
|---|---|---|---|---|
| A. Universal calibration | Fixed electronics/geometry response and broad population trends | New mineralogy, pore EC, clay/bound water, contact, fabric, support | **Reject for acceptance**; independent ERDC evidence and synthetic LOFO attack are unfavorable | Attractive but physically unsupported |
| B. Soil-family calibration | Broad texture/plasticity/mineral groups | Within-family chemistry and project compaction/fabric variation | Possible screening prior, not a final acceptance model | Moderate lab burden; risk of wrong-family assignment |
| C. Project-specific calibration | Actual source material, Proctor, water/density range, operator/fixture | Later material drift, weather chemistry, new lift/support, extrapolation | **Minimum credible density route** | Reduces “instant gauge” value but may fit labs/contractors already running Proctors |
| D. One-point field verification | Additive local bias near one state | Slope, curvature, water interaction, heteroscedasticity, wrong model | Insufficient alone | Fast but creates false confidence |
| E. Multiple physical references | Bias/slope/range plus empirical prediction interval | Unseen materials and long-term drift | Required for defensible early use | Highest burden; safest |

## Minimum credible calibration chain

### 1. Factory electronics/fixture calibration

- Traceable open/short/R-C impedance references across range.
- Force, acceleration, heater energy, temperature, and timebase calibration.
- Reference block/phantom that exercises the complete fixture, not only the AFE.
- As-found/as-left records and device-specific coefficients.
- Device interchangeability study; no silent transfer from one prototype.

### 2. Material characterization

- unique source/material ID;
- D698 or D1557 curve and method;
- gradation, oversize correction, LL/PL/PI where relevant;
- particle specific gravity if phase calculations use it;
- representative pore-water EC and temperature range;
- exclusions for organic, frozen, cemented, saline, or oversize material until validated.

### 3. Laboratory state grid

Minimum early grid per project material:

- three density levels spanning roughly 90%, 95%, and 100% of MDD;
- three water levels: dry of optimum, near optimum, wet of optimum;
- at least three independently prepared replicates per cell;
- randomized acquisition order and blind labels;
- known mold mass/volume and reference water content;
- full sensor repositioning, not repeated button presses without remounting.

One specimen at one density/water point can set an offset; it cannot show whether the slope reverses or the water-density interaction aliases.

### 4. Independent field verification

Use paired physical references at low/mid/high expected compaction and water range. A historical public D7830 workflow used multiple sites/readings and accepted density/water references; the current purchased edition controls the actual count and procedure.

Recommended development minimum, beyond any standard minimum:

- three or more field locations spanning the operating range;
- three repositioned instrument readings per location;
- accepted density and water reference at each location;
- at least one deliberately failing location near 92–94% RC;
- no model update after viewing blind validation results.

## Hierarchical model policy

A safe model can use layers without pretending they remove physics:

1. factory electronics correction;
2. soil-family prior;
3. project-material calibration;
4. field bias check;
5. out-of-domain detector;
6. prediction interval;
7. PASS / FAIL / INCONCLUSIVE decision.

No layer may overwrite raw readings. Every result records device, fixture, model, material, Proctor, calibration, and software hashes.

## Out-of-domain and fail-closed rules

Automatically refuse a density result when any of these occur:

- impedance outside calibrated magnitude/phase hull;
- reference or standardization check fails;
- temperature, pore EC proxy, water, or impact response outside training range;
- electrode contact/repeat dispersion exceeds limit;
- model receives the wrong/missing material or Proctor ID;
- surface wet film, frozen/cemented material, exposed metal, or suspected utility;
- prediction interval crosses the decision boundary;
- calibration age or drift limit exceeded.

Machine-learning confidence is not enough. Distance from the training distribution and replicated physical inconsistency must be explicit.

## Does calibration destroy the value proposition?

For a universal $999 “place and read density” gauge: **yes, current evidence says the required calibration burden destroys that promise.**

For a geotechnical lab or contractor already performing Proctors and reference tests: **possibly not.** A $999–$1,499 instrument could add many rapid screening points between required references, provided it reduces total labor/rework and never replaces a reference near the uncertainty boundary.

The useful business claim would be:

> More spatial information and faster process control from a project-calibrated screen, with automatic referral to accepted physical testing.

It would not be:

> Universal replacement for sand cone or nuclear density testing.

## Calibration kill criteria

Stop the density product if V0/V1 shows any of the following:

- every new source requires a full 3×3×3 lab grid and frequent field recalibration with no meaningful reduction in reference tests;
- a one-point field check cannot hold bias within ±1 pcf across the project range;
- device-to-device coefficients do not transfer after factory reference calibration;
- out-of-domain detection misses high-error cases;
- model updates materially change historical PASS/FAIL results without a controlled revalidation;
- the 95% prediction interval remains too wide to classify a commercially useful portion of field results.

