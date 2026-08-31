# Original brief (2026-08-31)

*The prompt both studies in `studies/` were given, reproduced verbatim.*

---

# GOAL: TRY TO KILL THE $999 SOIL DENSITY GAUGE

You are the principal engineer responsible for determining whether the attached product concept should exist.

Your objective is NOT to validate my idea.

Your objective is to aggressively attempt to disprove it.

The proposed product is a sub-$1,500 non-nuclear construction soil density/moisture gauge based primarily on electrical/electromagnetic measurements of compacted soil.

Assume the founders are willing to build custom hardware, firmware, mobile software, calibration software and machine-learning models.

Assume they have access to a professional engineering firm, Proctor testing, sand-cone testing, nuclear gauge comparison testing and real construction projects for physical validation.

## Core Question

Can a commercially useful instrument be built with approximately:

* <$500 prototype hardware
* <$300 eventual production COGS
* $999–$1,499 retail price

that can determine dry density and moisture accurately enough for construction compaction testing under a defensible ASTM D7830-type workflow?

Do not assume the answer is yes.

---

## Research Requirements

Use current primary sources wherever possible.

Investigate:

1. ASTM D7830/D7830M-25.

2. ASTM D1556.

3. ASTM D6938.

4. ASTM D698 and D1557.

5. ASTM D3740.

6. Existing devices including:

   * TransTech SDG 200
   * Humboldt EDG
   * Humboldt EDGe
   * Troxler nuclear gauges
   * Troxler 4590
   * similar international instruments

7. Academic literature concerning:

   * soil dielectric properties
   * impedance spectroscopy of soil
   * resistivity
   * moisture/density coupling
   * temperature effects
   * salinity effects
   * clay/mineralogy effects
   * soil-electrode contact
   * electrical measurement depth

8. Relevant U.S. patents and patent applications.

Start with, but do not limit yourself to:

* US6963205
* US7219024
* US10161893
* US11268922
* US11680920
* US12560565
* US12411101
* Electrical Density Gauge LLC patent families

Determine current legal status rather than assuming it from age.

This is an engineering patent landscape, NOT a legal opinion.

---

# Required Workstream 1 — Physics

Develop a first-principles explanation of what electrical properties change with:

* soil density
* porosity
* water content
* degree of saturation
* soil mineralogy
* salinity
* temperature
* particle-size distribution

Determine whether density and moisture are fundamentally identifiable from impedance measurements or whether the inverse problem is underdetermined.

Explicitly identify confounding variables.

Do not use vague statements such as “machine learning can solve it.”

Explain exactly what independent information exists in the measured signals.

---

# Required Workstream 2 — Sensor Architecture

Generate at least FIVE physically distinct sensing architectures.

Examples may include:

* penetrating electrodes
* four-electrode resistivity
* capacitive/fringing-field sensing
* coaxial sensing
* multiple-depth electrodes
* multi-frequency impedance
* hybrid impedance plus another inexpensive sensor modality

Do not copy known patented implementations.

For each architecture evaluate:

* effective measurement volume
* depth
* repeatability
* contact sensitivity
* manufacturing cost
* field durability
* operator sensitivity
* patent risk
* calibration burden

Rank them.

---

# Required Workstream 3 — Electronics

Determine whether commodity electronics can produce sufficiently accurate measurements.

Evaluate parts such as:

* AD5940/AD5941
* dedicated impedance analyzers
* DDS + ADC approaches
* alternative AFEs

Develop a realistic prototype architecture.

Include:

* excitation
* sensing
* analog front end
* shielding
* grounding
* calibration reference
* MCU
* BLE
* temperature sensing
* power

Estimate realistic measurement uncertainty introduced by the electronics.

Do NOT assume that because a chip nominally measures impedance, field measurements will be accurate.

---

# Required Workstream 4 — Identifiability Simulation

Build a computational experiment.

Create physically plausible synthetic soil datasets covering:

* density
* porosity
* moisture
* temperature
* conductivity
* soil type

Use published dielectric/electrical relationships where defensible.

Determine whether a multi-frequency impedance spectrum contains sufficient independent information to recover:

* wet density
* moisture
* dry density

Explore sensitivity and degeneracy.

Show cases where two physically different soils could generate effectively indistinguishable measurements.

The simulation does not prove feasibility.

Its purpose is to identify where physical testing must focus.

---

# Required Workstream 5 — Calibration Strategy

Compare:

A. universal calibration

B. soil-family calibration

C. project-specific calibration

D. one-point field verification

E. multiple physical reference measurements

Determine the minimum calibration burden that could realistically produce acceptable results.

Determine whether calibration burden destroys the commercial value proposition.

---

# Required Workstream 6 — Statistical Acceptance

Define a rigorous validation methodology.

Do not use R² alone.

Evaluate:

* MAE
* RMSE
* bias
* repeatability
* reproducibility
* Bland-Altman style comparison
* 95% prediction intervals
* false-pass rate
* false-fail rate

Pay particular attention to a common acceptance requirement such as 95% of Proctor maximum dry density.

A false PASS is more serious than a false FAIL.

Determine the accuracy necessary to make pass/fail decisions useful near the specification boundary.

---

# Required Workstream 7 — Patent Attack

Create a claim-oriented patent map.

Do not simply list patents.

For each material active patent:

* identify independent claims
* summarize the required claim elements
* identify which proposed sensor architectures might potentially implicate those elements
* identify credible alternative architectures
* identify expired prior art

Highlight anything that could prevent commercialization.

Do not provide a legal FTO opinion.

Instead produce a document suitable to hand to patent counsel.

---

# Required Workstream 8 — ASTM Gap Analysis

Compare the proposed instrument and workflow against the currently available requirements and descriptions of ASTM D7830/D7830M-25.

Identify:

* requirements that appear straightforward
* requirements needing physical validation
* requirements needing the full purchased standard
* areas where the proposed product may not conform

Do NOT call the product “ASTM approved.”

Distinguish:

* instrument capability
* test-method conformity
* agency/project acceptance

---

# Required Workstream 9 — Competitor Teardown

Determine why incumbent products cost thousands of dollars.

Separate:

* actual electronics cost
* mechanical cost
* calibration cost
* certification/testing
* sales/distribution
* support
* warranty
* liability
* low market volume
* regulatory burden
* intellectual property
* defensibility

Determine whether an $800–$1,500 product is economically plausible or whether hidden costs make the premise unrealistic.

---

# Required Workstream 10 — Experimental Design

Design the smallest physical experiment capable of killing or strongly supporting the concept.

The experiment should be cheap and fast to perform.

Prefer off-the-shelf electronics.

Do not design the commercial enclosure.

Specify:

* equipment
* sensor prototypes
* soil samples
* number of states
* density levels
* moisture levels
* replicates
* measurements
* ground-truth methods
* analysis

Define quantitative PASS/FAIL thresholds before data collection.

---

# Required Workstream 11 — Prototype BOM

Develop:

### V0 bench prototype BOM

Target:
<$500 where reasonably possible.

### V1 field prototype BOM

Target:
<$500.

### Production BOM

Target:
<$300 at meaningful production quantity.

Identify the components where the targets are unrealistic.

---

# Required Workstream 12 — Failure Mode Analysis

Create an engineering FMEA covering at minimum:

* poor soil contact
* rocks
* voids
* uneven surface
* wet surface
* highly conductive soil
* clay
* salts
* metallic debris
* buried utilities
* extreme moisture
* temperature
* sensor wear
* electrode corrosion
* calibration mismatch
* operator error
* wrong Proctor
* wrong soil calibration
* firmware error
* model drift

For every failure mode identify whether the product can automatically detect it.

---

# Deliverables

Create:

/docs/EXECUTIVE_VERDICT.md

/docs/PHYSICS.md

/docs/PATENT_LANDSCAPE.md

/docs/ASTM_GAP_ANALYSIS.md

/docs/SENSOR_ARCHITECTURES.md

/docs/ELECTRONICS.md

/docs/CALIBRATION.md

/docs/VALIDATION_PLAN.md

/docs/FMEA.md

/docs/BOM.md

/docs/EXPERIMENT_V0.md

/analysis/

containing executable code used for simulations, sensitivity analysis and statistical evaluation.

Also create a root README explaining the complete reasoning chain.

---

# Rules

Cite claims.

Prefer primary sources.

Clearly distinguish:

FACT

INFERENCE

ASSUMPTION

UNKNOWN

Do not hide inconvenient findings.

Do not assume AI/ML can resolve physically non-identifiable variables.

Do not optimize the product until feasibility has been established.

Do not design around a patent by merely changing cosmetic geometry.

Do not declare success based on correlation alone.

Do not recommend commercialization merely because a prototype produces plausible numbers.

Whenever a critical unknown cannot be resolved analytically, define the minimum physical experiment needed to resolve it.

---

# FINAL VERDICT

At the conclusion, choose exactly one:

## A — BUILD IT

Physics, IP, accuracy and economics all appear viable.

## B — BUILD THE EXPERIMENT ONLY

Concept is plausible but a specific physical unknown must be resolved before product development.

## C — PIVOT

Core idea works only with a materially different sensing/calibration/product architecture.

## D — KILL IT

There is a fundamental physics, IP, calibration, accuracy or economic reason the product should not be pursued.

Give the strongest argument AGAINST your final conclusion before defending it.

The goal is to prevent the founders from spending money on a seductive but technically bad idea.
