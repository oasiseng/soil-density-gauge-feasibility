# Physics: what state is needed, and what can be observed cheaply?

## Direct answer

The required state depends on the decision.

For a conventional earthwork acceptance decision, the minimum reported state is:

\[
x_{acceptance}=\{\rho_d,\;w,\;\rho_{d,max}^{correct\ Proctor},\;location/depth,\;uncertainty\}
\]

where dry density \(\rho_d=M_s/V_t\), gravimetric water \(w=M_w/M_s\), and relative compaction is \(RC=\rho_d/\rho_{d,max}\). The correct project soil and correct D698/D1557 reference are part of the state; without them, a numerically precise `96%` can be wrong.

For actual performance, the state is richer:

\[
x_{performance}=\{e\text{ or }n,\;S_r,\;suction,\;fabric,\;stress\ state,\;stiffness,\;strength,\;permeability,\;lift\ thickness/bonding,\;uniformity\}
\]

**FACT:** `95% Proctor` is a specification index, not a constitutive property.  
**INFERENCE:** A future performance instrument should measure stiffness/moisture/uniformity directly, but an inspector cannot substitute that score for density unless the contract or agency authorizes a performance specification.

## Phase identities

For a three-phase soil:

\[
\rho_{wet}=\rho_d(1+w),\qquad
\theta=w\frac{\rho_d}{\rho_w},\qquad
n=1-\frac{\rho_d}{\rho_s},\qquad
S_r=\frac{\theta}{n}
\]

These equations reveal the inverse problem. A dielectric sensor is primarily sensitive to volumetric water \(\theta\), not separately to \(w\) and \(\rho_d\). The product \(w\rho_d\) can remain nearly constant while dry density changes. Mineral density \(\rho_s\), pore structure, and bound-water behavior add further unknowns.

**FACT:** ASTM D8153 explicitly treats dielectric sensing as volumetric-water measurement and requires independent bulk density to obtain dry density or gravimetric water. [ASTM D8153-22](https://store.astm.org/d8153-22.html)

## What each cheap observable actually constrains

| Observable | Dominant physical information | Density-specific information | Important confounders | Information per dollar |
|---|---|---:|---|---|
| Wet mass + known bulk volume | Total mass per volume | Direct, after moisture correction | Volume error, lost fines, representative sample | **Highest for acceptance**, but destructive |
| Dielectric/permittivity | Volumetric water and phase fractions | Weak through porosity/solid fraction | Clay, mineral permittivity, bound water, salinity, temperature, geometry | High for moisture; low for universal density |
| Conductivity/complex impedance | Ionic pathways, polarization, water connectivity | Indirect through porosity/tortuosity | Pore-water EC, clay surface conduction, contact, temperature | Useful nuisance/soil-state channel |
| Thermal volumetric heat capacity | Heat capacity of solids + water per bulk volume | Independent solid-mass term | Solid specific heat, water estimate, spacing/contact, small sample volume | **Best inexpensive independent non-destructive equation** |
| Controlled impact force/deflection | Stress-strain response, stiffness, damping | Correlated, not defining | Suction, stress state, fabric, support layer, plate contact, lift thickness | High for performance screening |
| Acoustic/surface-wave response | Wave velocity, modes, damping | Correlated through stiffness and mass density | Geometry, boundaries, heterogeneity, coupling | Moderate; difficult inverse geometry |
| Penetration resistance | Local strength/work | Correlated | Coarse particles, suction, rate, operator alignment | Moderate and inexpensive; intrusive |
| Temperature | Corrects other channels | None alone | Gradients and sensor self-heating | Essential nuisance measurement |

## Electrical forward problem

A useful first approximation to the real permittivity is a complex refractive-index mixture:

\[
\sqrt{\epsilon_{eff}}\approx
\theta\sqrt{\epsilon_w}+(1-n)\sqrt{\epsilon_s}+(n-\theta)\sqrt{\epsilon_a}
\]

and complex permittivity is

\[
\epsilon^*(\omega)=\epsilon'(\omega)-j\left[\epsilon''_{relax}(\omega)+\frac{\sigma(\omega)}{\omega\epsilon_0}\right].
\]

Density changes the solid and air fractions. Water has a much larger dielectric contrast, so modest water differences can overwhelm the density signal. At the lower frequencies practical for cheap impedance AFEs, ionic conduction, interfacial polarization, clay surface conduction, and electrode polarization are often at least as important as the bulk dielectric mixture.

For clean porous media an Archie-like term can be illustrative:

\[
\sigma_b\sim \sigma_w\phi^m S_r^q,
\]

but it is not a universal clay-soil equation. [Friedman's review](https://www.sciencedirect.com/science/article/pii/S0168169904001255) documents dependencies on water, solution conductivity, structure, particle shape, clay, and temperature.

The terminal measurement is not the intrinsic material alone:

\[
Z_{measured}=Z_{bulk}(\rho_d,w,soil,T,\sigma_w,\omega,geometry)+Z_{contact}(surface,pressure,electrode,\omega)+Z_{fixture}.
\]

Four-terminal sensing can greatly reduce lead and interface resistance in the voltage measurement, but it cannot remove current-injection geometry, electrode polarization, soil disturbance, or an unrepresentative near-surface contact zone. [Contact-impedance study](https://academic.oup.com/gji/article/193/1/187/735167)

## Why multi-frequency EM is still underdetermined

Eight frequencies do not automatically produce eight independent state equations. Adjacent spectral points are strongly correlated samples of a small number of relaxation/conduction processes. Unknown pore-water EC, clay surface conductivity, contact impedance, temperature, mineral permittivity, and geometry can each move the spectrum in directions that resemble water or porosity changes.

**FACT:** The ERDC six-soil study found weak within-soil dry-density relationships for the electrical CASE device despite more attractive pooled trends. [ERDC/GSL TR-16-28](https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf)  
**INFERENCE:** A model can achieve a high pooled \(R^2\) by recognizing soil family or broad density differences and still be unsafe at the 95% boundary within one project material.

The repository's transparent synthetic stress test uses CRIM phase mixing, pore and surface conduction, clay dispersion, temperature, and contact impedance. It found cross-soil pairs separated by about 6.9 pcf that were within roughly one optimistic EM noise unit per spectral channel. The exact number is an **ASSUMPTION-dependent simulation result**, not empirical accuracy. See [`analysis/outputs/identifiability_summary.md`](../analysis/outputs/identifiability_summary.md).

## What thermal adds

Neglecting air heat capacity:

\[
C_v\approx\rho_d c_s+\theta\rho_w c_w,
\qquad
\rho_d\approx\frac{C_v-\theta\rho_w c_w}{c_s}.
\]

This is qualitatively different from another EM feature: the solid mass contributes directly. That makes dielectric volumetric water plus heat capacity the most interesting non-destructive V0 pair.

It is not automatically accurate. At \(\rho_d=1800\ \mathrm{kg/m^3}\), \(\theta=0.18\), and \(c_s=800\ \mathrm{J/(kg\,K)}\), the repository's first-order optimistic budget gives about 6.5 pcf combined one-sigma density uncertainty for 2% heat-capacity, 0.01 m³/m³ water, and 4% solid-specific-heat uncertainties. Achieving a combined 1 pcf would require roughly 0.34% heat-capacity, 0.0018 m³/m³ water, and 0.51% solid-specific-heat one-sigma precision if errors share the budget equally. See [`uncertainty_budget_summary.md`](../analysis/outputs/uncertainty_budget_summary.md).

**FACT:** Published heat-pulse/TDR work reports density errors on the order of 0.08–0.12 Mg/m³ in favorable recent studies, several pcf above near-boundary needs. [Peng et al. (2022)](https://clst.cau.edu.cn/module/download/downfile.jsp?classid=0&filename=ebe1c6b28f4f4773a2791bb6d7eeea7e.pdf)  
**UNKNOWN:** Whether a shallow, rugged, repeatable heat-pulse fixture on compacted construction soil can do substantially better after project-specific calibration.

## What impact and acoustics add

A controlled impulse can estimate contact stiffness, damping, resonance, force-time response, and possibly deflection. These are independent of EM and directly relevant to deformation performance.

However:

\[
response=f(E,\nu,\rho,\text{suction},\text{fabric},\sigma_0,\text{plate},\text{lift},\text{subgrade},\text{contact}).
\]

There is no unique inversion from one impact waveform to dry density. ASTM's stiffness and impact methods explicitly warn that density relationships are material/moisture/procedure specific. [ASTM D6758](https://store.astm.org/standards/d6758) and [ASTM D5874](https://store.astm.org/d5874-24.html)

**INFERENCE:** Impact should be retained as a performance channel and as a density-correlated feature only after project calibration. The user interface must never imply that a high modulus proves a density pass.

## Cheapest defensible measurement sets

### For contractual density acceptance

1. Excavate a representative amount.
2. Measure wet mass.
3. Measure hole/sample volume by a calibrated displacement method.
4. Measure water content by a rapid method with D2216 dispute fallback.
5. Compute dry density and compare with the correct Proctor.

This is the cheapest set that measures the defining quantities. The product opportunity would be workflow speed and volume accuracy, not discovering density from a weak proxy. Optical hole-volume approaches have promising results but active patent families and material outliers; non-optical displacement alternatives deserve counsel review and physical testing.

### For fast non-destructive screening

1. Multi-frequency EM for volumetric water/electrical state.
2. Temperature.
3. Controlled impact for stiffness/damping.
4. Replicated spatial measurements.
5. A calibrated confidence/out-of-domain detector.

Output should be `consistent / suspicious / reference test required`, plus separately labeled moisture and stiffness estimates. An equivalent Proctor estimate is secondary and project-calibrated.

### For the decisive research experiment

1. Four-terminal impedance spectrum.
2. Independent heat-pulse heat-capacity measurement.
3. Controlled force/acceleration impulse.
4. Known specimen mass, volume, gravimetric water, soil identity, temperature, and Proctor state.

This set maximizes independent physics per prototype dollar. It tests both possible businesses: an ASTM-correlated density screen and a richer compacted-soil performance screen.

## Physics conclusion

**FACT:** Density and gravimetric moisture are not universally identifiable from impedance alone.  
**INFERENCE:** Project-specific empirical estimation can still be commercially useful if it has an explicit inconclusive region and physical reference checks.  
**UNKNOWN:** Whether thermal or impact response supplies enough stable, field-scale independent information to reduce project-specific density error below about 2 pcf without an unacceptable calibration burden.  
**ACTION:** Resolve that unknown with the pre-registered experiment in `EXPERIMENT_V0.md`; do not design a commercial enclosure first.

