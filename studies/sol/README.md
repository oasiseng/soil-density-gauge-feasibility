# Sol — compacted-soil measurement feasibility

> **ASTM defines how today's industry accepts an answer. Physics defines what answers are possible. Do not confuse the two.**

This project aggressively tests whether a sub-$1,500 non-nuclear construction-soil density/moisture instrument should exist. It begins with the engineering decision, not with a cheaper copy of an incumbent electrical gauge.

## Outcome

**B — BUILD THE EXPERIMENT ONLY.**

Do not productize a $999 density gauge. Build only the modular V0 rig and controlled specimen experiment. Universal EM-only density is rejected by the physics/evidence attack; hybrid thermal and impact channels contain enough independent information to justify one cheap, pre-registered kill test.

Start with [the executive verdict](docs/EXECUTIVE_VERDICT.md).

## The reasoning chain

1. **Define the decision.** Contract acceptance requires dry density, gravimetric water, the correct Proctor MDD, relative compaction, location/depth, and uncertainty. Actual performance also depends on void ratio/saturation, suction/fabric, stiffness/strength, lift support, and uniformity.
2. **Measure what is observable.** EM is primarily a volumetric-water/electrical-state channel. It does not universally separate dry density and gravimetric water. Thermal heat capacity adds a solid-mass term; impact adds performance response.
3. **Attack identifiability.** Pooled correlations can hide weak within-soil behavior. The synthetic stress test deliberately produces spectral degeneracy and leave-one-soil-out failure.
4. **Attack the acceptance threshold.** Near 95% Proctor, false-pass control requires much tighter combined uncertainty than a plausible early low-cost gauge. A three-way inconclusive region is mandatory.
5. **Attack calibration.** Universal and one-point schemes are insufficient. Project-specific multi-state calibration plus physical field references is the minimum credible density workflow—and may erase the convenience proposition.
6. **Attack IP.** Active claims occupy penetrating electrodes, planar arrays/backers, impedance electronics, Proctor-to-field calibration, GPR, and optical hole-volume paths.
7. **Attack economics.** Parts can be cheap; calibration, validation, ruggedness, support, channel margin, warranty, liability, and low volume are not.
8. **Spend only on the decisive unknown.** Test whether density sensitivity survives remount/contact/water/chemistry/support variation and whether independent thermal/impact channels reduce blind project-specific error.

## Direct answer: cheapest useful measurements

| Goal | Measurement set |
|---|---|
| Defensible density by definition | Excavated wet mass + calibrated volume + rapid/reference water content |
| Fast non-destructive construction screen | EM spectrum + temperature + controlled impact + spatial repeats + conservative confidence |
| Highest-value V0 science | Four-terminal EIS + heat pulse + instrumented impact on known mold states |

The first is the best ASTM-facing product pivot. The second may become a better performance-control product. The third is what should be built now.

## Documents

- [Executive verdict](docs/EXECUTIVE_VERDICT.md)
- [Physics and identifiability](docs/PHYSICS.md)
- [Sensor architectures and ranking](docs/SENSOR_ARCHITECTURES.md)
- [Electronics architecture and uncertainty](docs/ELECTRONICS.md)
- [Calibration strategy](docs/CALIBRATION.md)
- [ASTM gap analysis](docs/ASTM_GAP_ANALYSIS.md)
- [Patent landscape for counsel](docs/PATENT_LANDSCAPE.md)
- [Validation and statistical acceptance](docs/VALIDATION_PLAN.md)
- [Engineering FMEA](docs/FMEA.md)
- [Prototype and production BOM](docs/BOM.md)
- [Competitor and adjacent-instrument teardown](docs/COMPETITOR_TEARDOWN.md)
- [V0 decisive experiment](docs/EXPERIMENT_V0.md)
- [Primary-source register](docs/SOURCE_REGISTER.md)

## Executable analysis

The [`analysis`](analysis/README.md) folder contains:

- a transparent synthetic phase/EM/thermal/impact forward model;
- pooled, leave-one-soil-out, and project-specific prediction attacks;
- spectral nearest-neighbor degeneracy search;
- sensitivity/Jacobian calculations;
- 95% Proctor false-pass/false-fail analysis;
- direct and thermal density uncertainty budgets;
- focused unit tests.

Run:

```powershell
cd analysis
python -m pip install -r requirements.txt
python run_all.py
python -m unittest -v test_analysis.py
```

Results are regenerated in [`analysis/outputs`](analysis/outputs/identifiability_summary.md). Random seeds and frequencies are recorded in `simulation_manifest.json`.

## Evidence boundaries

- Synthetic results are **not** validation, calibration, or expected product accuracy.
- Google patent status is a search indication, not a legal conclusion.
- Public ASTM pages do not replace purchased controlled standards.
- A sensor correlation does not authorize project acceptance.
- Impact stiffness is not density; dielectric water is not gravimetric water without independent density.
- No field PASS should be issued until blind validation, agency acceptance, QA controls, and professional review are complete.

## Next decision

Fabricate only the V0 modules and run the first one-soil interim gate. If density response is smaller than full-remount variation, stop that channel immediately. Continue to the full 81-specimen Phase 1 only when the pre-registered bench and signal/noise gates pass.
