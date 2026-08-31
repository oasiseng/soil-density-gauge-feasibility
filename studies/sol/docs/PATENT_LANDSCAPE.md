# Engineering patent landscape

## Scope and limitation

This is a claim-oriented engineering screen for U.S. patents found in the review. It is **not** a freedom-to-operate, validity, non-infringement, or legal-status opinion. Google Patents expressly describes its legal-status data as an assumption. Patent counsel must verify status, term, ownership, continuations, prosecution history, claim construction, and the actual product configuration before commercialization.

The landscape is crowded because low-cost electronics are not the novel part. Active claims focus on electrode/ground-plane geometry, selection of measurement volumes, frequency-domain processing, lab-to-field calibration workflows, GPR modes, and optical hole-volume workflows.

## Claim-family map

| Family / reviewed status indication | Independent-claim engineering gist | Architectures potentially implicated | Engineering alternative to discuss with counsel |
|---|---|---|---|
| [US6963205B2](https://patents.google.com/patent/US6963205B2/en), Google indicates expired-lifetime | Electrode measurement of a material; equivalent electrical parameters and regression/correlation used for wet density and water, then dry density | Basic contact-electrode density gauge | Expired prior art remains relevant to novelty; do not assume broad “EIS soil gauge” claims are available |
| [US7219024B2](https://patents.google.com/patent/US7219024B2/en), Google indicates expired-lifetime | Impedance measurement with material model and compaction/process correction to estimate physical properties | Model-driven electrical density gauge | Same: useful prior art, not an active blocking right by status indication |
| [US10161893B2](https://patents.google.com/patent/US10161893B2/en), Google indicates active | Penetrating electrode assembly with an insulated/sheathed surface portion; spectral/complex-impedance measurements used for subsurface property | Driven-pin EIS, multi-depth electrodes | Bare four-terminal research pins, thermal/impact channels, or a geometry outside every claim element; counsel must compare actual claim language |
| [US11268922B2](https://patents.google.com/patent/US11268922B2/en), [US11680920B2](https://patents.google.com/patent/US11680920B2/en), [US12560565B2](https://patents.google.com/patent/US12560565B2/en), Google indicates active continuation family | Multiple substantially planar electrodes with conductive/insulated backer or ground structure; selectable transmit/receive arrangements and different material volumes | Surface fringing plates, ring/array electrodes, multi-depth planar sensing | Avoid treating a different cosmetic pattern as a design-around; consider non-planar four-terminal pins, TDR, thermal, impact, or direct measurement after counsel analysis |
| [US12411101B2](https://patents.google.com/patent/US12411101B2/en) and related [US11604155B2](https://patents.google.com/patent/US11604155B2/en), [US11977040B2](https://patents.google.com/patent/US11977040B2/en), Google indicates active | Excitation/reference/response paths measuring magnitude and phase or impedance/dielectric response and correlating it to a material model | Most compact impedance electronics if claim combinations are met | Keep V0 as general laboratory instrumentation; counsel must map source/reference/return topology before product PCB freeze |
| [US11041796B2](https://patents.google.com/patent/US11041796B2/en), Google indicates active | Laboratory impedance readings on Proctor-mold states correlated with density/moisture, then field apparatus/model application | Project-specific Proctor calibration workflow | Physical-model fusion or direct mass-volume route may change the method, but deleting a step cosmetically is not sufficient |
| [US11592432B2](https://patents.google.com/patent/US11592432B2/en), Google indicates active | Parallel-plate or container laboratory material-under-test arrangement for electrical calibration/property determination | Lab calibration fixture around Proctor specimens | Use general four-terminal pin/TDR/thermal test fixtures only after claim review; purchase or license may be more rational than forced geometry |
| [US9863900B2](https://patents.google.com/patent/US9863900B2/en), Google indicates active | Crossed rectilinear/central planar electrode geometry for material property measurement | Planar surface arrays | Do not use crossed/central pattern without counsel; driven pins or non-EM modality |
| [US10324052B2](https://patents.google.com/patent/US10324052B2/en), Google indicates active | Multi-electrode EIT/EIS array and decomposition/tomographic estimation of volume elements | Electrode arrays and multi-depth inversion | Fixed four-terminal transfer measurement without tomography may differ; counsel must test all elements |
| [US9465061B2](https://patents.google.com/patent/US9465061B2/en), Google indicates active | Multi-electrode, multi-frequency electromagnetic characterization from a nonconductive structure with empirical property mapping | Capacitive/fringing arrays | Simple TDR or direct physical route; claim mapping required |
| [US10330616B2](https://patents.google.com/patent/US10330616B2/en), Google indicates active | Generator, transmit/receive/reference/return paths and phase/magnitude processing for material property | Reference-channel impedance instruments | Different acquisition does not guarantee clearance; map actual signal path |
| [US10527570B2](https://patents.google.com/patent/US10527570B2/en), Google indicates active | Tomographic/multi-position electrical response and deviation/property inference | EIT arrays and spatial mapping | Single transfer geometry or non-electrical channel, subject to counsel |
| [US12241885B2](https://patents.google.com/patent/US12241885B2/en), Google indicates active through an adjusted 2034 date | UWB/FMCW or pulsed GPR, selectable moisture/material modes, permittivity correlation, calibration curves, and density/thickness/moisture outputs for pavement materials | Microwave/GPR density/moisture puck or roller integration | Low-frequency galvanic EIS is physically different; a radar pivot needs an early claim chart |
| [US9273951B2](https://patents.google.com/patent/US9273951B2/en), Google indicates active | Material-interacting/optical device used to determine excavated void volume with mass and moisture/drying for density | Optical/laser/camera hole-volume product | Non-optical calibrated displacement; counsel must assess doctrine and dependent claims |
| [US10125464B2](https://patents.google.com/patent/US10125464B2/en), Google indicates active/reinstated | Point-cloud hole volume using calibration object, selected ground plane/grid operations, and excavated mass/density | Photogrammetric/structured-light hole volume | Non-optical volume or a substantially different algorithm/measurement principle, only after counsel review |

## Detailed priority attacks

### 1. Penetrating electrode spectrum

`US10161893B2` is the first counsel priority if V0 evolves into driven probes. The engineering risk is not the word “sheathed” alone; the claim combination includes penetration, an insulated portion, spectral response, and subsurface-property inference. A change from round to square pins would be cosmetic.

**Counsel question:** Does the proposed current/voltage pin structure, insertion depth, insulation, frequency sweep, and density/moisture inference satisfy every element of any independent claim or active continuation?

### 2. Planar electrode/backer continuation family

The `US11268922` continuation family targets the mechanically attractive surface puck. Multiple electrodes, selectable roles, conductive backers, insulation, and different sensed volumes are recurring elements.

**Counsel question:** Is there any commercially useful surface geometry outside the live claim set, or should the project license, abandon the planar approach, or use a different physical modality?

### 3. Lab-to-field calibration workflow

`US11041796B2` is commercially important because the proposed ASTM-like workflow naturally begins with Proctor specimens, electrical response, and a field model. Patent risk can exist in a method even if the field head geometry differs.

**Counsel question:** Which exact lab measurements and transformation/application steps are claimed, and can a physics-based thermal/impact workflow avoid them without sacrificing function?

### 4. Reference/response electronics

The `US12411101` family may reach a conventional low-cost impedance architecture. The product should not freeze a source/reference/response PCB until counsel compares every channel and calculation to the independent claims.

### 5. GPR and optical pivots

`US12241885B2` makes “just use cheap radar” legally nontrivial. Independent claim 1 combines UWB GPR, selectable moisture/material modes, permittivity correlation, calibration curves, and material-property output. Claims 21–23 cover a corresponding method and data handling. The current grant page indicates active status and an adjusted 2034 expiration date.

The optical pivot is also occupied. ERDC's photogrammetric performance does not create freedom to commercialize the method.

## Architecture exposure matrix

| Architecture | Geometry claims | Electronics claims | Calibration/method claims | Overall engineering risk |
|---|---:|---:|---:|---:|
| Surface multi-electrode EM plate | High | High | High | **Very high** |
| Penetrating multi-frequency electrodes | High | High | High | **Very high** |
| Coaxial/TDR | Medium | Medium | Medium/high | High; mature separate art also exists |
| EM + thermal | Medium | High for EM portion | Medium/high | Medium/high; potentially differentiated physics |
| EM + instrumented impact | Medium | High for EM portion | Medium | Medium/high; compaction-control patents also require search |
| Impact/moisture performance screen without density claim | Low/medium | Low/medium | Medium | Medium; conduct separate stiffness/compaction search |
| Optical direct hole volume | Low for EM | Low | Very high | **Very high** |
| Non-optical direct mass-volume-moisture | Low for EM | Low | Medium | Lowest reviewed path, not cleared |

## Expired prior art is not “free IP”

The apparent expiration of `US6963205B2` and `US7219024B2` may remove those specific enforceable rights, subject to counsel verification. Their disclosures can still:

- limit patentability of broad new claims;
- combine with other references in an obviousness analysis;
- leave later improvement claims enforceable;
- show that regression from impedance to density/moisture is old rather than a differentiator.

## Counsel handoff package

Before more than V0 research spending:

1. Verify current status, PTA/PTE/terminal disclaimers, maintenance fees, assignments, and continuations for every priority family.
2. Build element-by-element charts for the exact V1 head, electronics, calibration, and displayed outputs.
3. Search CPC classes and forward/backward citations for thermal-density, instrumented impact, TDR, surface-wave, and non-optical void-volume claims.
4. Analyze induced/contributory infringement risk in calibration software and cloud models, not only the hardware.
5. Decide license / redesign / abandon for each live family.
6. Preserve dated V0 notebooks and raw data; do not publish potentially patentable findings before counsel evaluates filing strategy.

**Patent conclusion:** IP does not prohibit a research experiment. It is a material commercialization gate, particularly for the simplest surface or penetrating EM product. The direct non-optical and performance-screen pivots appear less crowded in this initial screen but are not cleared.

