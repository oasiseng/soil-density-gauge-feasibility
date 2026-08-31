# Engineering failure mode and effects analysis

## Rating method

Scores are preliminary: severity (S), occurrence (O), and nondetection likelihood (D), each 1–5. `RPN=S×O×D` ranks development attention; it is not a substitute for engineering judgment. A high-severity mode is controlled even if its RPN is modest.

`Automatic detection` means detection by the proposed instrument before a density decision. `Partial` is not safe enough for an automatic PASS unless physical validation establishes sensitivity.

| Failure mode | Effect on result / safety | S | O | D | RPN | Automatic detection | Required control |
|---|---|---:|---:|---:|---:|---|---|
| Poor soil/electrode contact | Spectrum reflects interface; arbitrary density/water bias | 5 | 4 | 3 | 60 | Partial: reciprocity, contact range, reposition dispersion | Record insertion/contact metrics; repeat; fail closed |
| Rock under pin/plate | Shallow stiff/high-solid anomaly or incomplete insertion | 4 | 4 | 4 | 64 | Partial at best | Inspect, relocate, record insertion depth/force; material scope gate |
| Local void | Low stiffness/altered EM response unrepresentative of lift | 4 | 3 | 4 | 48 | Partial through spatial inconsistency | Minimum spatial replicates; map heterogeneity; reference test |
| Uneven/rough surface | Air gap/plate rocking/contact-area error | 4 | 4 | 3 | 48 | Partial via tilt/force seating | Surface preparation rule; seating waveform; invalidate excess tilt |
| Wet surface film/puddle | Dominant conductive/dielectric layer; false water/density | 5 | 3 | 4 | 60 | Partial; high conductance is not unique | Prohibit standing water; dry/prep surface; visual confirmation; fail closed |
| Highly conductive soil | AFE saturation and loss of dielectric sensitivity | 4 | 3 | 2 | 24 | Yes for range/saturation; cause unknown | Range checks; reduce excitation; declare outside calibration |
| High-plasticity clay | Bound water/surface conduction and strong suction effects | 5 | 4 | 4 | 80 | No reliable automatic classification | Separate calibration/exclusion; Atterberg/material ID required |
| Salts / changing pore-water EC | Large impedance shift mistaken for water/porosity | 5 | 3 | 4 | 60 | Partial via spectrum; cannot uniquely separate | EC perturbation study; project water/soil controls; OOD rule |
| Metallic debris | Distorted EM field, apparent conductivity, impact anomaly | 5 | 3 | 4 | 60 | Partial through extreme response/reposition | Relocate; metal/utility screening; no PASS on anomalous spectra |
| Buried electrical utility | Bad data; possible contact/electrical hazard | 5 | 2 | 5 | 50 | No—device is not a locator | Utility clearance, low energy/current limiting, warning and safe procedure |
| Very dry soil | Poor galvanic contact and high impedance | 4 | 3 | 3 | 36 | Partial via impedance/contact | Wider range, repeat fixture, exclusion if contact check fails |
| Near-saturated soil | Conductive response and mechanical softening dominate | 5 | 3 | 3 | 45 | Partial through water/range | Saturation/OOD gate; no extrapolation |
| Frozen/cemented/treated soil | Entire model and method scope invalid | 5 | 2 | 4 | 40 | Temperature finds some frozen states only | Scope questionnaire, temperature, material records; mandatory exclusion |
| Temperature extreme/gradient | Conductivity, permittivity, force, battery, and thermal bias | 4 | 4 | 2 | 32 | Yes for sensor temperature; gradient partial | Multi-point temperature; chamber correction; range lockout |
| Lift too thin / weak or stiff subgrade | Impact response belongs to layered system, not tested lift | 5 | 4 | 5 | 100 | No reliable automatic depth separation | Lift thickness metadata; impact used as performance index only; field study |
| Sensor/electrode wear | Geometry/contact changes; drift | 4 | 4 | 3 | 48 | Partial via count/reference | Replaceable wear parts, dimensional gauge, life limit, as-found checks |
| Electrode corrosion/contamination | Polarization and contact bias | 4 | 4 | 3 | 48 | Partial via reference/visual | Defined alloy/finish, cleaning, inspection, replace interval |
| Pin depth/spacing error | Changes sampled volume and cell factor | 5 | 3 | 3 | 45 | Yes if instrumented; otherwise no | Mechanical stop/encoder; spacing ID; reject incomplete insertion |
| Thermal needle spacing/bending | Large heat-capacity/density inversion bias | 5 | 3 | 4 | 60 | Partial by resistance/inspection | Calibrated rigid fixture, sacrificial needles, post-use dimensional check |
| Thermal contact gap | Heat curve reflects contact resistance | 5 | 4 | 4 | 80 | Partial via curve diagnostics | Insertion protocol, duplicate insertion, reference block, fail closed |
| Impact energy drift | Stiffness/damping shift mistaken for soil | 4 | 3 | 2 | 24 | Yes with force/energy measurement | Measure each input waveform; reject out-of-tolerance impact |
| Plate seating / repeated impact densification | Nonstationary response and optimistic stiffness | 4 | 3 | 3 | 36 | Yes if trend monitored | Prescribed seating, limited impacts, use impact last, report first/last trend |
| Actuator pinch/unintended fire | Operator injury | 5 | 2 | 2 | 20 | Yes through interlocks if implemented | Guard, two-state enable, lift sensor, timeout, mechanical stop |
| Calibration material mismatch | Plausible but biased density and false PASS | 5 | 4 | 5 | 100 | Partial OOD; similar spectra may pass | Positive material/Proctor ID, field references, prediction interval |
| Wrong soil calibration selected | Entire model wrong | 5 | 3 | 3 | 45 | Administrative detection possible | Barcode/project lock, photo/location check, no free-text default |
| Wrong Proctor / effort / oversize correction | Wrong relative compaction despite correct density | 5 | 3 | 5 | 75 | No physical sensor can know | Controlled Proctor import, reviewer approval, material reconciliation |
| One-point favorable recalibration | Hides slope/water interaction and false PASS | 5 | 3 | 5 | 75 | No | Locked multi-point policy and blind validation; audit trail |
| Operator reposition/pressure error | Repeatability and selection bias | 4 | 4 | 3 | 48 | Partial via tilt/force/repeat dispersion | Guided workflow, full reposition replicates, training, operator study |
| Spatial cherry-picking | Missed weak areas; optimistic acceptance | 5 | 3 | 5 | 75 | GPS pattern can detect some | Prespecified random/systematic sampling plan and immutable locations |
| Low battery/brownout | Corrupt excitation, impact, or record | 4 | 3 | 1 | 12 | Yes | Voltage/current checks; brownout lockout; transactional storage |
| AFE/reference drift | Systematic impedance bias | 4 | 3 | 2 | 24 | Yes if complete reference path checked | Pre/post references, interval limits, as-found review |
| Force/temperature calibration expired | Biased fusion feature | 4 | 3 | 2 | 24 | Yes administratively | Calibration lockout; device clock and signed certificates |
| Firmware unit/sign/index error | Wrong density/water or decision | 5 | 2 | 4 | 40 | Not reliably in field | Independent calculation tests, signed build, golden datasets, rollback |
| Screen/report calculation divergence | PASS display differs from project record | 5 | 2 | 4 | 40 | Automated comparison possible | One authoritative calculation object; report regression test |
| Model leakage/overfitting | Impressive validation and poor deployment | 5 | 4 | 5 | 100 | No per reading | Grouped soil/project holdouts; immutable blind set; preregistration |
| Model drift after update | Historical decisions no longer reproducible | 5 | 3 | 4 | 60 | Yes through monitoring/versioning | Version pinning, revalidation, historical replay, change control |
| OOD detector false negative | Confident result on unseen state | 5 | 3 | 5 | 75 | By definition missed | Adversarial validation, conservative hull, reference referral |
| Time/location mismatch with reference | Apparent model error or false validation | 4 | 3 | 4 | 48 | Partial via timestamps/GPS | Tight pairing, spatial diagram, moisture-change limit |

## Highest-priority development controls

1. **Layer/support separation:** impact cannot be called density or lift modulus until thin-lift/subgrade effects are quantified.
2. **Calibration identity:** wrong soil or Proctor is both likely and undetectable from physics alone; lock the data chain.
3. **Model validation:** grouped blind holdouts prevent soil-family leakage.
4. **Clay/salt/contact adversaries:** build them into V0 rather than treating them as later edge cases.
5. **Thermal fixture geometry/contact:** measure spacing and curve quality; otherwise the independent equation is illusory.
6. **Three-way decision:** no automatic PASS inside the empirical uncertainty band.

## Automatic-detection conclusion

The product can automatically detect electronics range failures, temperature, battery, calibration age, some contact failures, impact-energy drift, and inconsistent repeats. It cannot reliably detect wrong Proctor, a subtly wrong soil model, lift/subgrade coupling, a representative-looking rock/void, or every OOD material. Those residual modes require controlled metadata, spatial sampling, reference tests, and engineer/technician judgment.

