# BOM — V0 bench, V1 field prototype, and production cost estimates

**Labels:** prices are ESTIMATES (ASSUMPTION) at 2026 distributor/retail levels unless marked FACT with a source; they are meant to show *where* the targets break, not to be a purchasing list. Quantities: V0 = 1 unit, V1 = 3–5 units, production = 1,000 units/yr (a "meaningful" volume for this market — see COMPETITOR_TEARDOWN.md on why even 1,000/yr is optimistic).

---

## 1. V0 bench prototype (target < $500) — for the identifiability experiment only

Purpose: answer the physics questions in EXPERIMENT_V0.md with off-the-shelf instruments; no enclosure, no BLE, no product firmware.

| Item | Purpose | Est. cost |
|---|---|---|
| EVAL-AD5940BIOZ (or third-party AD5940 breakout) | 4-wire impedance 1–200 kHz (σ channel) | $150–200 |
| NanoVNA-H4 (50 kHz–1.5 GHz, 4" display) | S11 of a coaxial 4-spike probe for ε′ at 100–500 MHz; TDR transform | $100 |
| 4× stainless rods 6 mm × 250 mm + 1× central rod; HDPE/PTFE template block; SMA bulkheads; RG-316 coax | Pin arrays: (i) Wenner 4-pin at 100 mm spacing for the AD5940; (ii) coaxial 5-spike head (Purdue geometry, expired) for the VNA | $60 |
| 10 kΩ NTC thermistors ×3 (in hollow pin, in bed, air) + ADS1115/ADS1220 breakout | Bulk soil temperature to ±0.1 °C | $25 |
| Precision standards: 100 Ω, 1 kΩ 0.01 % resistors; 47 pF, 470 pF NP0 capacitors; SMA open/short/load kit | Open/short/load and RC "soil emulator" | $30 |
| Conductivity pen (pore water EC) | Pore-water EC of mixing water and extracts | $25 |
| Microcontroller dev board (any) + laptop scripts | Logging | $15 |
| Consumables: cables, connectors, epoxy | | $30 |
| **Total** | | **≈ $435–485** |

Not in this BOM (assumed available at the partner engineering firm, FACT per the brief's assumptions): Proctor equipment, molds, oven, balance, sand cone, drive cylinders, nuclear gauge, soils and index tests. If a bench impedance analyzer (E4990A-class) is available, use it as ground truth for the electronics.

Where the < $500 target is unrealistic for V0: it is realistic only because the reference instruments and soils are borrowed. A stand-alone V0 with its own compaction mold set and balance would be ≈ $2,000–3,000.

## 2. V1 field prototype (target < $500 per unit, 3–5 units)

Purpose: a hand-carried unit that a technician can use beside a nuclear gauge on real projects, running the intended calibration workflow.

| Subsystem | Parts (est. qty 5) | Est. cost/unit | Notes |
|---|---|---|---|
| σ channel AFE | AD5940 + passives, precision RTIA (0.01 %, 5 ppm/°C) | $25 | FACT: AD5940 ≈ $8–12 in small qty (distributor list) |
| ε′ channel | Si5351/AD9851 DDS, RF buffers (OPA659/ADA4817 ×3), 50 Ω driver, dual 12-bit 40–65 MSPS ADC (e.g., AD9231-class) or two single ADCs, low-C RF switches (PE4259 ×4) | $70–110 | Direct-sampling I/Q (patent-motivated, ELECTRONICS §3); alternative AD8302 path ≈ $35 but see PATENT_LANDSCAPE §3.2 |
| Digital | nRF52840 module with FCC/ISED modular grant (BLE 5), or ESP32-S3 module; small FPGA/CPLD or MCU DSP for I/Q accumulation | $25–45 | FPGA (iCE40-class) adds $10–15 |
| Temperature | NTC in pin tip + 24-bit ADC; board temp sensor | $8 | |
| Electrode head | Rigid machined template (aluminium or glass-filled nylon), 4 spring-loaded stainless pins with depth stops, guarded coax, quick-release for pin replacement | $120–180 | Machining at qty 5 dominates |
| Power | 2× 18650 + BMS + USB-C charger + regulators | $25 | |
| Enclosure | IP65 off-the-shelf box, handle, strain reliefs, standardization plate/RC plug | $45–60 | |
| PCB (4-layer, RF stack-up) ×1–2 boards | Fab + assembly at qty 5 | $60–90 | |
| Tablet/phone | Customer-supplied (as EDGe does — FACT) | $0 | |
| **Total** | | **≈ $380–545** | |

Where the < $500 target is unrealistic for V1: the machined pin template and the RF sampling channel. At qty 5 the honest range is $450–650 with the direct-sampling channel; dropping to an AD8302 detector reaches $400 but incurs the TransTech '101 exposure. Firmware, app and calibration software are labour (hundreds of engineer-hours) and are not in a BOM.

## 3. Production BOM (target < $300 at 1,000 units/yr)

| Subsystem | Est. cost at 1k | Notes |
|---|---|---|
| σ AFE (AD5940) + precision passives | $14 | |
| ε′ channel (DDS, buffers, dual ADC, switches) | $38–55 | Dual ADC is the swing item |
| MCU + BLE module (certified) | $12–18 | |
| Small FPGA/CPLD (if direct sampling) | $6–10 | |
| Temperature (NTC, ADC) | $3 | |
| Power (cells, BMS, charging) | $14 | |
| Electrode head: cast/molded template, 4 spring pins with replaceable tips, depth stops, guarded harness | $45–70 | Tooling ($15–30k) amortized separately |
| Enclosure (custom molded, IP65), handle, labels | $25–35 | Tooling ($20–40k) amortized separately |
| PCB fab + assembly + test | $28–40 | |
| Standardization plate/RC emulator plug | $6 | |
| Packaging, case, cables, manual | $18 | |
| **Materials subtotal** | **≈ $209–283** | |
| Factory calibration & test labour (30–45 min/unit incl. emulator sweep) | $25–40 | Not "materials" but part of COGS |
| Tooling amortization at 1k/yr over 3 yrs ($40–70k) | $13–23 | |
| Warranty reserve (1 yr, 5 %) at $999 price | $15–25 | Standard consumer-electronics reserve (ASSUMPTION) |
| Certification amortization (FCC/ISED via module, CE/EMC EN 61326 testing ≈ $15–30k) | $5–10 | |
| **Fully loaded COGS** | **≈ $270–380** | |

Where the < $300 target is unrealistic: **fully loaded COGS lands at $270–380**, so the target is achievable only on materials and only if the RF channel is simplified. At a $999 price that is a 60–73 % gross margin on the unit — healthy *if* the volume exists. At 200 units/yr (a realistic first-years number for this market, R2 §B) tooling and certification amortization triple and COGS is $330–470.

## 4. What the BOM cannot buy

INFERENCE. Nothing in these tables changes the physics or the calibration burden. A $2–4k Chinese EDG clone already exists (R2, FACT), so a $999 electrical gauge is a price move into a market that has not adopted the $2k or $10k versions. The components where the *targets* are unrealistic (RF channel, machined head) are also the components that deliver whatever accuracy is achievable; cutting them to hit $300 produces a device at the "cheap 1 %/1°" instrument floor of 5–12 pcf (ELECTRONICS §4), which no calibration can repair.
