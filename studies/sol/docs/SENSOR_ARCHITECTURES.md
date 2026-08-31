# Sensor architectures

## Evaluation basis

The architectures are physically distinct, not cosmetic variations. Measurement volumes are order-of-magnitude **ASSUMPTIONS** until electrostatic/thermal/mechanical models and physical dye/block tests establish them. Patent risk is an engineering screen only; counsel must analyze claims and prosecution history.

| Rank for V0 | Architecture | Primary observation | Approximate sampled zone | Contact/operator sensitivity | Durability/cost | Calibration burden | Patent screen | Decision |
|---:|---|---|---|---|---|---|---|---|
| 1 | Four-terminal driven-pin EIS | Complex transfer impedance, 100 Hz–200 kHz | Between/under pins; spacing and depth scale the zone | Medium; insertion and current contacts matter | Rugged pins; low electronics cost | High across soil/EC/water | High around driven-electrode and spectral families | **Build as research channel** |
| 2 | Dielectric + dual-needle heat pulse | EM volumetric water plus volumetric heat capacity/conductivity | Centimeters around needles | High spacing/contact; small volume | Fragile needles; moderate cost | Soil heat capacity and texture required | Moderate; thermal claims need counsel search | **Build to test independent mass equation** |
| 3 | Instrumented impulse plate + EM | Force, acceleration, damping, resonance plus moisture state | Plate diameter and stress bulb; may include underlying lift | High to seating, lift/support, impact consistency | Mechanical wear; moderate cost | Project/material and geometry specific | Moderate; compaction-control families exist | **Build as performance channel** |
| 4 | Coaxial/TDR spike | Propagation time, attenuation, apparent permittivity/conductivity | Near probe rods along insertion depth | High to installation gaps and coarse particles | Rugged if replaceable; moderate | Soil-specific constants and reference moisture/density | Moderate/high; mature and patented art | Keep as benchmark, not first custom build |
| 5 | Surface fringing multi-spacing capacitance | Depth-weighted apparent complex permittivity | Strong near-surface weighting; depth grows with spacing | Very high to roughness, gap, wet film, pressure | Excellent durability; cheap | Very high; geometry and surface correction | High in active planar-array/backer families | **Do not lead V0** |
| 6 | Acoustic/surface-wave ring + EM | Wave speed, modes, attenuation plus moisture | Geometry-dependent stress/wave field | High to coupling and boundaries | Moderate; inexpensive sensors | High; inverse geometry and support layer | Moderate | Research only after impact channel works |
| 7 | Direct mass + non-optical volume + rapid moisture | Defining mass/volume/water quantities | Excavated hole/sample | Operator affects excavation and volume | Cheap but slower/destructive | Calibration of scale/volume/moisture | High around optical methods; alternative displacement claims need search | **Best ASTM-facing pivot** |

## 1. Four-terminal driven-pin EIS

Two outer pins inject a current-limited sinusoid; two inner pins measure voltage with negligible current. Multiple spacings and insertion depths can test how response changes with volume.

Advantages:

- Direct access to resistive and reactive response.
- Cheap, replaceable steel pins.
- Four-terminal acquisition suppresses lead and voltage-electrode resistance.
- Geometry can be made analytically and numerically inspectable.

Failure modes:

- Pin insertion disturbs compacted soil and can bridge rocks/voids.
- Current-electrode polarization, pore-water EC, clay surface conduction, and temperature remain.
- Different pin penetration changes geometry.
- Active patents cover important combinations of penetrating/sheath geometry, spectral acquisition, and property inference; see `PATENT_LANDSCAPE.md`.

V0 configuration: a non-product laboratory jig with independently replaceable straight pins, recorded insertion force/depth, selectable spacing, low-energy excitation, and open/short/R-C references. Counsel must clear any later product geometry.

## 2. Dielectric plus dual-needle heat pulse

One needle supplies a known heat pulse; a second records temperature rise versus time. A nearby EM structure estimates volumetric water. The pair attempts the heat-capacity inversion in `PHYSICS.md`.

Advantages:

- Adds a genuinely independent solid-mass-sensitive equation.
- Components are inexpensive.
- Slow thermal acquisition relaxes ADC bandwidth.

Failure modes:

- A 1% needle-spacing error can produce order-percent heat-capacity error.
- Coarse fill prevents insertion and creates nonrepresentative contact.
- Small measurement volume makes local rock/void effects severe.
- Mineral heat capacity/texture remains a nuisance variable.

The V0 goal is not a polished probe. It is to determine whether within-one-soil density sensitivity survives realistic insertion/contact variation.

## 3. Instrumented impulse plate plus EM

A guided mass or voice-coil/solenoid applies a repeatable low-energy impulse through a small plate. A force sensor and high-bandwidth accelerometer capture input and response; EM and temperature characterize moisture/electrical state.

Advantages:

- Directly measures a performance-related response.
- Inexpensive force and MEMS channels.
- Can detect nonuniformity through repeated spatial tests.
- May support a future stiffness/moisture product even if density inversion fails.

Failure modes:

- Response includes plate contact, lift thickness, underlying support, suction, fabric, and stress state.
- Repeated impacts can seat the plate or alter weak surfaces.
- A small impulse may be dominated by near-surface crust; a large impulse increases safety and mechanical cost.

The instrument must report `impact stiffness index` until independently validated. `Field modulus` requires a defined stress/deflection method and reference correlation.

## 4. Coaxial/TDR spike

TDR measures travel time and attenuation along a known transmission-line geometry. It can separate some permittivity and conductivity behavior better than low-frequency terminal impedance.

**FACT:** ASTM D6780/D6780M-26 provides a current field TDR workflow with material limitations and soil-specific calibration constants. [ASTM D6780/D6780M-26](https://store.astm.org/d6780_d6780m-26.html)

It is valuable as an experimental comparator. It does not solve the product alone: driven rods, installation gaps, coarse particles, and calibration remain.

## 5. Surface fringing multi-spacing capacitance

Planar electrodes avoid penetration and are mechanically attractive. Different spacings shift the depth weighting but do not create sharp layers. Surface water, roughness, pressure, air gaps, and the unknown sensitivity kernel can dominate.

This architecture is ranked low because it combines the weakest density identifiability with some of the densest active patent coverage, including multi-electrode plates and conductive/insulating backers.

## 6. Acoustic/surface-wave ring plus EM

Piezo or MEMS receivers around a controlled source could observe velocity, dispersion, and damping. In a half-space, wave velocity is related to modulus and density, but both are unknown and the compacted lift is a finite layer. Boundary inversions add cost and ambiguity.

Keep this as a second-stage branch only if impact waveforms show repeatable modes that carry information not already in force/acceleration features.

## 7. Direct mass-volume-moisture instrument

This is the least glamorous and most physically defensible architecture. Excavated wet mass, a calibrated hole volume, and rapid water content determine dry density by definition.

Design targets:

- volume one-sigma error below 0.6% if a roughly 1 pcf combined density target is desired;
- capture/loss control for fines and oversized particles;
- a rapid moisture method with a dispute/reference fallback;
- automatic balance, volume-standard, and plausibility checks.

Optical point-cloud hole volume is not a clean design-around: active Troxler and U.S. Army patent families require counsel review, and ERDC field data show outliers. Alternative fluid/membrane, calibrated granular displacement, or reusable conformable bladder concepts must be assessed both technically and legally.

## Recommended V0 research architecture

Build a modular test rig, not a product puck:

1. Four-terminal EIS fixture with two spacings.
2. Removable dual-needle heat-pulse module.
3. Guided instrumented impact module used last or on an adjacent specimen zone.
4. Independent temperature and insertion/contact records.
5. Known mold mass, volume, D2216 water, Proctor identity, and blind specimen labels.

Do not combine every sensor into one enclosure. Physical separation and replaceable fixtures make it possible to learn which domain contains real information before paying the integration penalty.

## Ranking by commercial question

| Commercial question | Best route | Why |
|---|---|---|
| Cheapest defensible ASTM-facing density | Direct mass-volume-moisture | Measures the defining quantities |
| Fast non-destructive project screen | EM + impact + temperature | Moisture/electrical state plus independent performance response |
| Best experiment for latent density information | EM + heat pulse | Adds an independent solid-mass equation |
| Lowest mechanical complexity | Surface EM plate | Cheap, but weak physics and high calibration/IP risk |
| Long-term performance product | Defined impact/LWD-like response + moisture | Measures what settlement/stiffness specifications may eventually value |

