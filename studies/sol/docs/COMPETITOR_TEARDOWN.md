# Competitor and adjacent-instrument teardown

## Summary

Incumbents are not charging thousands because impedance converters are expensive. They sell a field-hardened measurement system: fixture, calibration, material workflow, standards history, reports, training, service, warranty, distribution, and liability. The strongest adjacent products often measure stiffness directly rather than claiming universal density.

## Product comparison

| Product | Actual physical measurement | Calibration/workflow | What it establishes | Current commercial signal | Relevance to $999 concept |
|---|---|---|---|---|---|
| TransTech SDG 200 | Surface electrical impedance spectroscopy / dielectric response | Soil model uses Proctor/gradation/plasticity inputs; standardization plate and periodic calibration | Empirical wet density/water, then dry density | Manufacturer says D7830 conformity; quote-based pricing | Closest nonpenetrating incumbent; demonstrates calibration is part of device |
| Humboldt legacy EDG | Driven-electrode electrical response | Field soil model and physical references | Empirical density/water | [Discontinued product page](https://www.humboldtmfg.com/electrical-density-gauge-edg.html) | Penetration did not eliminate model burden |
| Humboldt EDGe | Wide-band electrical response, 10 kHz–40 MHz | Separate laboratory and field systems build/apply material model | Empirical density/water | Starter listed at $10,780; lab $5,115 and field $7,535 when reviewed | Bandwidth/fixture/calibration far beyond a $15 chip |
| Troxler 3430/3440 | Gamma interaction for density; nuclear moisture channel | Standard blocks, licensed radiation program, operator procedures | Established D6938-type field density/moisture | Quote; widely used by agencies | High burdens, but direct transmission has a more density-specific physical interaction |
| Troxler 4590 eGauge | Low-activity radiation density plus separate EM moisture | Device calibration and D8167 workflow | Density from radiation, moisture from EM | Quote-based premium instrument | Not proof that EM can measure density; its channel separation supports the identifiability critique |
| Clegg Impact Soil Tester | Deceleration/impact value from falling mass | Defined hammer/test procedure; material-specific correlations | Impact strength/stiffness index | Mature international product family | Cheap response physics is useful, but ASTM D5874 does not make it density |
| ZORN LWD | Known drop load and plate deflection/acceleration | Mechanical calibration, seating, defined plate/load, standards and service network | Dynamic deformation modulus/bearing response | Multiple rugged systems, calibration centers, apps/reports | Strong model for a performance product; mechanics/service—not ADCs—create value |
| Loadman II | Falling-weight deflection measured by accelerometer | Defined 10 kg/80 cm system and repeat compaction ratio | Bearing-capacity modulus, deflection, compaction ratio | Established Finnish portable system | Shows a compact impact device is plausible; it remains a 16 kg defined load test, not a tiny density puck |

## Closest electrical competitors

### TransTech SDG 200

The [SDG 200 product page](https://transtechsys.com/products/sdg200) and [manual](https://transtechsys.com/pdf/SDG200Manual.pdf) describe a non-nuclear surface instrument using soil-model inputs and a unique standardization plate. Its workflow reinforces three points:

1. the apparent reading depends on a material model;
2. standardization/calibration and operator procedure are inseparable from hardware;
3. the manufacturer states conformity to a method, not “ASTM approval.”

An inexpensive clone would inherit the physics and validation burden even if its PCB cost fell by 80%.

### Humboldt EDG and EDGe

Humboldt's [legacy EDG](https://www.humboldtmfg.com/electrical-density-gauge-edg.html) used driven darts/electrodes and is now discontinued. Its successor [EDGe](https://www.humboldtmfg.com/electrical-density-gauge-model-e-edge.html) separates laboratory and field hardware and advertises a 10 kHz–40 MHz range. The reviewed listed prices total substantially more than $10,000 for a usable lab/field workflow.

That price includes much more than an AFE, but the separate lab component is also a warning: calibration burden is not incidental.

## Nuclear and low-activity products

The [Troxler 3430/3440](https://troxlerlabs.com/road-reader-model-3430-3440-moisture-density-gauge/) supports backscatter/direct-transmission density and moisture workflows used by contractors/agencies. Nuclear operation imposes licensing, training, storage, leak testing, transport/security, and disposal burdens, but gamma interaction provides a more direct density-sensitive mechanism than low-frequency soil impedance.

The [Troxler 4590](https://troxlerlabs.com/egauge-model-4590-soil-density-gauge/) matters because it uses low-activity radiation for density and a separate EM moisture system. It should not be represented as an all-electrical competitor. Its architecture is evidence that water and density channels benefit from independent physics.

## International and performance-adjacent instruments

The [ZORN LWD](https://www.zorn-instruments.com/light-weight-deflectometers/) measures dynamic deformation modulus and is supported by rugged mechanics, plausibility checks, calibration services, and multiple international test frameworks. It provides a result in roughly two minutes, but uses a defined drop mass and plate—not a hidden regression from a few-dollar accelerometer.

Finland's [Loadman II](https://www.loadman.fi/en/loadman.html) uses an internal falling weight and accelerometer-derived deflection to report bearing-capacity modulus and compaction ratio. The published configuration is about 16 kg with a 10 kg falling mass and 80 cm fall height. It demonstrates that portable impulse testing is mature while also showing why a tiny “thunk” device samples a different stress/volume regime.

The [Clegg product family](https://www.clegg.com.au/products.html) uses defined hammer masses and reports impact value under [ASTM D5874](https://store.astm.org/d5874-24.html). Density correlations remain material/moisture specific.

## Why the price is high

| Cost/defensibility layer | Why it matters |
|---|---|
| Electronics | Small fraction; precision references, protection, range switching, raw storage still exceed the AFE price |
| Mechanical fixture | Defines measurement volume, seating, load, electrode depth, and field repeatability |
| Calibration | Standards, fixtures, labor, certificates, as-found records, annual service, model creation |
| Validation | Multiple soils/projects, reference testing, ruggedness, reproducibility, agency studies |
| Standards/acceptance | Committee participation, method maintenance, procurement and agency approvals |
| Sales/distribution | Demonstrations, long technical sales, dealer margin, low annual volume |
| Support/training | Operators need material selection, calibration, interpretation, troubleshooting |
| Warranty/repair | Harsh field use, replaceable wear parts, loaners, spares, shipping |
| Liability | Incorrect acceptance can cause rework, settlement, claims, and professional exposure |
| IP | Patents, licenses, counsel, and inability to use the simplest geometries/workflows |
| Data/reporting | Traceable results, firmware/model change control, exports, records, audit support |

## Competitive opening

A sub-$1,500 product can be commercially distinct if it does one of these honestly:

- high-density **screening/map** between required physical tests;
- defined **stiffness + moisture + uniformity** process control;
- faster **direct mass-volume-moisture** workflow;
- inexpensive modular research hardware for labs developing local correlations.

It is not differentiated merely by reproducing an impedance correlation with cheaper silicon. The commercial moat would need to be validated failure detection, simpler calibration, auditable uncertainty, and a workflow that lowers total testing/rework cost.

