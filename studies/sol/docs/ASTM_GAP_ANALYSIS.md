# ASTM and acceptance gap analysis

## Three different claims

These must never be conflated:

1. **Instrument capability:** the hardware can repeatably measure specified observables over defined conditions.
2. **Test-method conformity:** the complete apparatus, calibration, verification, procedure, calculations, reporting, and qualified agency comply with the controlled current method.
3. **Agency/project acceptance:** the owner/specification permits that method and accepts the instrument/workflow for payment or acceptance.

ASTM does not “approve” a product. A marketing statement must not say `ASTM approved`.

## Current D7830 fact pattern

**FACT:** ASTM's official page lists [D7830/D7830M-25](https://store.astm.org/d7830_d7830m-25.html) as the active 18-page edition, approved in 2025. It covers in-place density and water content of non-frozen unbound soil and soil-aggregate using an electromagnetic soil-density gauge. The public description states that wet density and gravimetric water are correlated from complex impedance to empirical soil models, with dry density calculated afterward. It identifies in-process earthwork quality control and possible acceptance use, not general site characterization.

**UNKNOWN:** The full current apparatus tolerances, mandatory calibration details, precision statements, reporting fields, and changes from historical editions. Purchase the current standard before claiming conformity.

## Gap matrix

| Topic | Current evidence | Proposed status | Gap / required action |
|---|---|---|---|
| Scope: non-frozen unbound soil/soil-aggregate | Public current ASTM scope | Compatible in concept | V0 must exclude frozen, cemented, organic, and unsupported materials until validated |
| In-process QC rather than site characterization | Public current ASTM scope | Compatible if marketed narrowly | Prevent foundation-capacity/site-characterization claims |
| Complex impedance correlated to empirical soil model | Public current ASTM description | AD5940 V0 can measure complex response | Physical validation must show the actual fixture and model meet current definitions |
| Wet density, gravimetric water, calculated dry density | Public current ASTM description | Planned outputs | Demonstrate traceable calculation and unit consistency from one authoritative engine |
| Soil-model input/preparation | Detailed historical editions; current clauses not public | Not designed | Buy D7830-25; implement only verified required inputs and tolerances |
| Apparatus geometry/frequency/measurement volume | Current details require purchased standard | V0 intentionally nonconforming research rig | Determine whether any chosen V1 architecture meets the apparatus definition |
| Standardization/check block | Historical workflow and incumbent manual indicate it | R-C electronics references alone are insufficient | Develop material/fixture standard if current method requires it; verify frequency and acceptance limits |
| Factory/periodic calibration | Historical workflow and incumbent practice | No quality system | Establish traceable calibration, interval, as-found/as-left records, and failed-calibration impact review |
| New-material verification against accepted methods | Historical editions; must confirm current | Central to plan | Use D1556/D2937/D6938 as applicable and D2216/rapid-water methods; record limitations |
| On-site bias/calibration | Historical editions; must confirm current | Planned project calibration | Predefine number/range/replicates and prohibit one favorable point |
| Repeatability/repositioning | Historical editions; current precision section required | Planned | Verify with ≥20 repositioned readings during development and current-standard procedure later |
| Temperature range/correction | Physics and historical workflow | Sensor planned, correction unvalidated | Environmental chamber and field gradient testing |
| Oversize/rock limitations | Reference methods and likely apparatus limits | Not resolved | Add gradation/material gate and automatic/manual invalidation |
| Report contents and rounding | Full current standard needed | Not implemented | Build a controlled report schema only after clause review |
| D3740 agency requirements | [D3740-26 index](https://store.astm.org/products-services/standards-and-publications/standards/geotechnical-engineering-standards.html) | Company access is not proof of compliance | QA system, competent staff, equipment records, proficiency/quality controls as applicable |
| Project specification approval | Owner-specific | Unknown | Obtain written method/instrument acceptance; D7830 existence is not authorization |

## Reference-method limitations matter

Ground truth is not a magical error-free label.

- [D1556/D1556M-24](https://store.astm.org/d1556_d1556m-24.html) measures in-place density by excavated mass and calibrated sand volume but is sensitive to hole execution, particles, vibration, and material condition.
- [D6938-23](https://store.astm.org/standards/d6938) is the incumbent nuclear method, with depth, chemical-composition, surface, and standardization considerations.
- [D2937-24](https://store.astm.org/d2937-24.html) is direct for suitable intact fine-grained material but has problems with coarse, hard, very soft, noncohesive, or deformable soils.
- Rapid moisture methods such as [D4959-24](https://store.astm.org/standards/d4959) can support field control, but disputed or borderline results need the specified reference path.

Validation should use at least two independent ground-truth routes on a subset and treat method disagreement as uncertainty, not automatically as instrument error.

## Proctor reference chain

Relative compaction is meaningful only if the field material matches the laboratory curve and the correct effort is used:

- [D698](https://store.astm.org/standards/d698) — standard effort.
- [D1557](https://store.astm.org/standards/d1557) — modified effort.

Required controls:

1. project and borrow-source ID;
2. sampled lift and station/depth;
3. current Proctor report and method/oversize correction;
4. material similarity/gradation/plasticity check;
5. field water and density timestamps;
6. model/calibration version;
7. raw measurement and uncertainty;
8. explicit wrong-soil/wrong-Proctor lockout.

## Straightforward items

- Unit-labeled acquisition and calculations.
- Temperature measurement.
- Battery/reference/self-check logging.
- Raw-data retention and report traceability.
- Limiting the claimed scope.
- Comparing against accepted water/density methods.

## Items requiring substantial physical validation

- effective measurement volume and depth weighting;
- density sensitivity independent of water, salinity, clay, and contact;
- within-soil accuracy around 95% Proctor;
- surface roughness/wet-film/rock/void bias;
- temperature and pore-water EC correction;
- repeatability, operator reproducibility, and device-to-device reproducibility;
- calibration transfer and model drift;
- empirical prediction interval and false-pass rate.

## Items requiring the purchased current standard

- apparatus definition and any prescribed operating frequencies/geometry;
- mandatory soil-model information and preparation;
- calibration/verification sequence and tolerances;
- standardization block and interval;
- number and placement of readings;
- calculation, correction, significant digits, and report requirements;
- precision/bias and mandatory limitations;
- exact changes introduced in the 2025 edition and related [WK93659](https://store.astm.org/workitem-wk93659).

## Likely nonconformities of the research rig

The proposed multi-physics V0 is intentionally an invention experiment, not a D7830 instrument. It may not match the method's apparatus definition, prescribed empirical model, standardization, or reporting. Impact and thermal channels can supplement a D7830-type workflow, but they do not automatically become part of that test method.

Commercial paths:

1. **Conforming electrical mode plus advisory channels:** only if counsel and the purchased standard confirm the electrical head/workflow conforms.
2. **Correlated screening tool:** clearly labeled non-acceptance unless project-authorized; physical reference required near boundary.
3. **New performance method:** develop precision/bias evidence and pursue agency pilots/consensus standard separately.
4. **Direct measurement pivot:** conform to the applicable mass/volume/water methods or develop a new/modified method.

## ASTM conclusion

**INFERENCE:** A D7830-type project-specific workflow is conceptually possible, but current conformity is unproven and cannot be designed from the public abstract. The largest gap is not paperwork: it is evidence that the chosen physical architecture can distinguish density from nuisance variables with controlled false-pass risk. Purchase and clause-map D7830-25 only after V0 demonstrates that signal.

