# Executive verdict

## The decision

Do not develop or market a $999 density gauge yet. Spend only enough to run the controlled V0 identifiability experiment.

The EM-only premise does not survive a first-principles attack as a universal instrument. Permittivity and conductivity mainly constrain volumetric water, ionic pathways, clay/interface polarization, and contact. Density enters indirectly through phase fractions and is confounded by gravimetric water, mineralogy, pore-water EC, temperature, fabric, and geometry. Multi-frequency samples are correlated observations of those processes, not automatically independent equations.

A hybrid experiment survives because two inexpensive channels add genuinely different physics:

- thermal volumetric heat capacity includes a solid-mass-per-volume term;
- controlled impact measures stress-strain response and may support a better performance-screening product.

Neither is proven accurate enough for density. That is the precise V0 unknown.

## What physical state is actually needed?

For current contract acceptance:

\[
\rho_d,\quad w,\quad \rho_{d,max}\text{ from the correct Proctor},\quad RC,\quad location/depth,\quad uncertainty.
\]

For actual earthwork performance, the important state also includes void ratio/saturation, suction, fabric, stiffness/strength, lift thickness/support, and uniformity. `95% Proctor` remains the acceptance interface, not the ceiling on instrument design.

## Cheapest measurement set

| Decision | Cheapest physically defensible set | Product implication |
|---|---|---|
| Contractual density | Excavated wet mass + calibrated bulk volume + rapid/reference moisture | Semi-destructive direct-measurement pivot; volume accuracy is the bottleneck |
| Fast process screen | EM spectrum + temperature + controlled impact + spatial repeats | Report moisture/electrical state, stiffness index, consistency, and confidence; refer boundary cases |
| Decisive density R&D | EM + heat pulse + impact on known mold states | Maximizes independent information per prototype dollar |
| Universal non-destructive density | No reviewed cheap set is currently defensible | Kill this claim unless blind evidence changes it |

## Findings that control the decision

### Physics

**FACT:** ASTM D8153 treats dielectric sensing as volumetric-water measurement and requires independent bulk density for dry density/gravimetric water. [ASTM D8153-22](https://store.astm.org/d8153-22.html)

**FACT:** Electrical response depends strongly on water, salinity, clay/surface conduction, structure, temperature, and contact. [Friedman review](https://www.sciencedirect.com/science/article/pii/S0168169904001255)

**INFERENCE:** Density and moisture are not universally identifiable from surface impedance alone. ML can interpolate a calibration; it cannot create a missing independent observable.

### Independent performance evidence

**FACT:** The Army's seven-soil non-nuclear study found calibration-dependent performance and recommended sand cone as the tested routine QC/QA volume-replacement method. [ERDC/GSL TR-13-27](https://usace.contentdm.oclc.org/digital/api/collection/p266001coll1/id/4380/download)

**FACT:** A later six-soil report showed weak within-soil density relationships for the electrical CASE device even when pooled trends looked stronger. [ERDC/GSL TR-16-28](https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf)

**FACT:** Optical hole-volume research reported useful pooled behavior but field spreads and outliers of several pcf, with volume-plane selection a major error. [ERDC TR-18-6](https://upload.wikimedia.org/wikipedia/commons/5/5f/A_photogrammetric_method_for_obtaining_soil_density_-_USACE-p266001coll1-7771.pdf)

### Simulation

The transparent synthetic attack—not a validation—found:

- pooled EM-only results can look better than leave-one-soil-out performance;
- materially different states about 6.9 pcf apart can be close in normalized EM spectral space;
- even a favorable constructed project-specific EM+impact case was about 2.2 pcf RMSE;
- thermal inversion is highly sensitive to volumetric-water and solid-heat-capacity error.

See [`identifiability_summary.md`](../analysis/outputs/identifiability_summary.md) and [`uncertainty_budget_summary.md`](../analysis/outputs/uncertainty_budget_summary.md). These numbers define adversarial specimens; they do not predict hardware performance.

### Statistical acceptance

At a 120 pcf MDD, limiting `P(PASS | true RC=94%)` to 5% with an unguarded 95% threshold requires about 0.73 pcf combined one-sigma uncertainty under an optimistic Gaussian model. That includes the instrument, sampling, reference, and Proctor—not just electronics.

**INFERENCE:** A useful early product needs PASS / FAIL / INCONCLUSIVE logic. Replication reduces random reading noise but not wrong soil calibration, systematic bias, support-layer coupling, or wrong Proctor.

### ASTM

[D7830/D7830M-25](https://store.astm.org/d7830_d7830m-25.html) provides a current electrical-gauge workflow, but the V0 multi-physics rig is not thereby conforming. The full current standard must be purchased and clause-mapped after the physical signal survives. Instrument capability, method conformity, and project acceptance are separate gates. Never use `ASTM approved`.

### Patent landscape

The simple product geometries are crowded:

- active penetrating-electrode spectrum claims;
- active planar multi-electrode/backer continuation families;
- active reference/response electronics and lab-to-field calibration families;
- active GPR and optical hole-volume families.

This does not block research. It makes a product PCB/head/calibration freeze irrational before counsel performs element-by-element claim charts. See `PATENT_LANDSCAPE.md`.

### Economics

The electronics are cheap; the system is not. A full hybrid production BOM can approach $300 only at meaningful volume and favorable mechanical/assembly assumptions. Calibration, field validation, support, warranty, distribution, agency work, liability, and IP explain much of incumbent pricing.

At $999, illustrative direct-sale contribution is thin before R&D/overhead and does not support ordinary reseller margins. $1,499 is a more credible floor for a supported advisory hybrid if validation succeeds.

## The exact unknown worth paying to resolve

> At fixed known soil and water state, is the density-induced change in EM + thermal + impact response larger and more stable than full-remount contact, temperature, chemistry, and support variation—and does it reduce blind project-specific dry-density RMSE to 2 pcf or less with conservative boundary referral?

`EXPERIMENT_V0.md` answers that with a sequential 81-specimen first phase, about $470 of lean hardware, independent mold mass/volume/water truth, adversarial equal-volumetric-water/salinity/contact cases, and locked stop rules.

## Strongest argument against this verdict

The experiment may be unnecessary spending. Two independent Army programs already found electrical density devices calibration-sensitive and weak at subtle within-soil changes. Recent thermal methods remain several pcf from near-boundary needs. Impact response is known to depend on moisture, suction, stress state, lift, and subgrade. Active patents occupy obvious EM and optical implementations. The acceptance-risk calculation demands substantially better precision than the likely physics. A rational skeptic can conclude that the density product is already dead and the founders should pivot directly to a performance screen or ordinary direct measurement.

## Why the experiment is still justified

That argument kills product development, but not the smallest experiment. The reviewed evidence does not directly test this controlled low-cost combination on construction compaction states with grouped blind validation and explicit equal-volumetric-water adversaries. Thermal heat capacity is an independent mass-sensitive equation, even if it is likely too noisy. Impact may fail as density and still establish a useful stiffness/moisture process screen. The experiment costs less than one incumbent instrument and has objective stop rules; a failed result prevents far larger enclosure, app, tooling, certification, and sales spending.

Authorized work should therefore be limited to:

1. the modular bench rig;
2. electronics/fixture verification;
3. the sequential Phase-1 specimen matrix;
4. locked analysis and a kill/pivot decision;
5. no commercial enclosure, agency claim, production PCB, or customer acceptance use.

## B — BUILD THE EXPERIMENT ONLY

The concept is plausible only as a tightly bounded multi-physics experiment. EM-only universal density is rejected; product development remains stopped until the specified physical unknown passes the pre-registered gates.

