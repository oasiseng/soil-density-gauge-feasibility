# ELECTRONICS — Can commodity parts measure what the physics requires?

**Labels:** FACT (datasheet/publication) · INFERENCE · ASSUMPTION · UNKNOWN. Uncertainty numbers come from `analysis/electronics_mc.py` and the instrument-only Cramér-Rao cross-check in `analysis/identifiability.py` (see README for the exact command).

---

## 1. What the front end must measure

From PHYSICS.md §2.3 and `figures/fig0_loss_tangent.png`: compacted soils are conductors below ~10–100 MHz (loss tangent > 1). The two observables that carry information are:

- **Bulk conductivity σ_b** — best measured at 1–200 kHz with a **four-electrode** scheme (contact impedance removed from the in-phase term; electrode polarization negligible above ~10 kHz for typical soils; FACT, GJI 2026).
- **Real permittivity ε′** — accessible only where tan δ ≲ 1–3, i.e., **≥ 30–100 MHz** for typical fills and ≥ 500 MHz for high-activity clays (Kelleners 2005 recommends > 500 MHz; TDR/GHz is cleanest; FACT). At those frequencies a hand-held device becomes an RF instrument: cable lengths, hand capacitance and pin geometry are all part of the measurement.

INFERENCE. A single commodity impedance AFE cannot cover both bands. The realistic prototype is a **split front end**: a low-frequency 4-wire impedance AFE for σ and a VHF/UHF reflectometric or resonant measurement for ε′. This is, in effect, what the Purdue TDR (K_a from travel time, EC_b from long-time attenuation) and the EDG (3 MHz C and R) each do in one channel; TransTech's 300 kHz–40 MHz SDG stops just where permittivity becomes clean.

## 2. Candidate parts and approaches

| Approach | Frequency reach | Accuracy class (after cal) | Cost (1–100 qty) | Verdict |
|---|---|---|---|---|
| **AD5940 / AD5941** (ADI) — integrated impedance AFE, 16-bit ADC, HS DAC, 4-wire capable, on-chip RTIA calibration | Excitation up to **200 kHz** (FACT, datasheet) | ~0.5–1 % |Z|, ~0.5–1° after RTIA/open-short cal (ASSUMPTION from typical performance; verify on EVAL-AD5940 with precision RC) | $8–12 IC; EVAL board ≈ $150 | Excellent for σ_b at 4E. **Cannot see permittivity in compacted soil** (tan δ ≫ 1 at 200 kHz). |
| **AD5933 / AD5934** | 1–100 kHz | ~1–2 %; 2-electrode oriented | $5–10 | σ only; worse than AD5940. |
| **DDS (AD9834 ≤ 37.5 MHz, AD9851 ≤ 70 MHz, Si5351 clock ≤ 200 MHz square) + AD8302 gain/phase detector** (≤ 2.7 GHz, 30 mV/dB, 10 mV/°) | 1 kHz–200 MHz+ | AD8302 gain nonlinearity ≈ ±0.2–0.5 dB, phase ≈ ±1° typical before linearization (FACT, datasheet ranges; exact numbers UNKNOWN at soil impedance levels) → 2–6 % |Z|, 1° phase unless linearized against standards; temperature drift of detector | $25–40 | Reaches ε′ band. **Patent hazard:** an analog reference-channel magnitude/phase detector with auto-ranging is the TransTech '155/'040/'101 architecture (PATENT_LANDSCAPE §3.2). |
| **VNA-on-a-chip / NanoVNA-class** (Si5351 + SA612 mixers + audio ADC; 50 kHz–900 MHz+; LibreVNA 100 kHz–6 GHz) | 50 kHz–GHz | After SOL calibration at the probe reference plane ≈ 1 % / 1° for |Γ| ~0.5 (ASSUMPTION; UNKNOWN for soil-load conditions) | $60–100 (NanoVNA-H4), ≈ $500 (LibreVNA) | **Best V0 tool** for ε′: S11 of a coaxial/quadrupole probe, TDR-like permittivity by time-gating or resonance. Not a product path (size, power, 2-port/50 Ω). |
| **Direct RF sampling**: DDS excitation + dual high-speed ADC (e.g., 12–14 bit, 40–125 MSPS) with digital I/Q lock-in in FPGA/MCU, or undersampling of a narrowband tone | to ~100 MHz (undersampled) | Limited by front-end buffer linearity and ADC clock jitter; 0.1–0.3 % / 0.1–0.3° plausible with averaging (ASSUMPTION) | $40–80 BOM (ADC + FPGA/MCU) | Product path for ε′; digital demodulation against the *known* excitation (no separate analog reference channel) — the architecture most clearly outside TransTech '101 (INFERENCE; needs counsel). Dev cost is highest. |
| **Dedicated bench impedance analyzers** (Keysight E4990A 20 Hz–120 MHz, Zurich MFIA ≤ 5 MHz, Sciospec ISX-3 ≤ 10 MHz) | to 120 MHz | 0.08–0.5 % basic | $10k–$40k | Ground-truth electronics for the V0 experiment if the partner lab has one; not a product path. |
| **True TDR module** (Acclima TDR-315-class: ~5 ps timebase, 12-bit waveform capture, US 6,657,443 expired) | ~1 GHz equivalent | VWC ±1 % with soil-specific calibration, ±3 % factory; bulk EC ±(5 % + 0.05 dS/m) (FACT, Campbell CS655 spec); K_a precision ≈ 1–2 % is an ASSUMPTION for true-TDR modules | $300 retail; module cost UNKNOWN | Proven soil permittivity path; needs a rugged coaxial spike head; timing ASIC is the cost/IP question (Acclima's newer patents: UNKNOWN). |

## 3. Realistic V1 prototype architecture (block level)

```
                 ┌────────────── rigid 4-pin template with depth stops ─────────────┐
                 │  P1 (I+)   P2 (V+)   P3 (V−)   P4 (I−)   + thermistor in P2 tip  │
                 └───┬─────────┬──────────┬──────────┬──────────────────────────────┘
        guarded coax │         │ Hi-Z RF  │          │
                     ▼         ▼ buffers  ▼          ▼
   ┌─────────────────────────────────────────────────────────────┐
   │ Analog switch matrix (low-C RF switches, PE4259-class)       │
   ├─────────────────────────┬───────────────────────────────────┤
   │ LOW-F σ channel          │ VHF ε′ channel                    │
   │ AD5940: 4-wire Z at      │ DDS/Si5351 tone 30–150 MHz →      │
   │ 1–200 kHz, on-chip RTIA  │ P1/P4 via 50 Ω; sense V(P2−P3)    │
   │ cal, 16-bit ADC          │ and I(shunt) with two RF buffers  │
   │                          │ → dual ADC (≥ 40 MSPS) →          │
   │                          │ digital I/Q against known tone    │
   ├─────────────────────────┴───────────────────────────────────┤
   │ Reference network: precision R (0.01 %, 5 ppm/°C), C (NP0)   │
   │ + open/short/load standards on the template; RC "soil        │
   │ emulator" plug for daily standardization                     │
   ├──────────────────────────────────────────────────────────────┤
   │ MCU + BLE 5 module (nRF52840, FCC/ISED modular grant)        │
   │ 24-bit thermistor ADC; board temperature sensor for drift    │
   │ 2× 18650 Li-ion, USB-C charge, ~8 h; IP65 case               │
   └──────────────────────────────────────────────────────────────┘
```

Design notes (INFERENCE unless marked):
- **Excitation.** ≤ 1 V p-p into the soil (EDGe uses < 1 V p-p, < 0.32 mW; FACT) keeps electrode electrochemistry linear and stays far below any intentional-radiator threshold; the BLE module carries the only certified radio.
- **Sensing.** Four-wire at low frequency is mandatory: the 2-electrode Monte Carlo gives 12–22 pcf instrument floor versus 3–8 for 4E (`results/electronics_mc.csv`). At VHF, "four-wire" degenerates because of capacitive coupling; treat the VHF channel as a two-port with the template as the reference plane and calibrate with SOL standards.
- **Shielding/grounding.** Guarded coax to each pin, guard driven at the pin potential to cancel cable capacitance; the template itself is the local ground plane *behind* the electrodes (not between them — see PATENT_LANDSCAPE §3.2 on the '565 backer-plate claim). Hand proximity changes parasitic capacitance by picofarads; the MC shows ±2 pF ≈ 1–2 pcf, so the template must isolate the operator's hands from the sensing plane.
- **Calibration reference.** Open/short/load at the pin tips plus a fixed RC network that mimics a mid-range soil (R ≈ 200 Ω ∥ C ≈ 50 pF). Troxler's dielectric-emulator patents ('614/'808) expire 2026-10-01 (FACT, Google Patents) — check before shipping a layered emulator block.
- **Temperature.** A thermistor in a pin tip gives *bulk* temperature; this is the single largest instrument-side lever (±1 °C → 3 pcf). Board temperature sensor for reference-resistor drift (50 ppm/°C × 30 °C = 0.15 %).
- **MCU/BLE/power.** Commodity; no accuracy impact.

## 4. Uncertainty budget (instrument side only, soil model assumed perfect)

INFERENCE from `analysis/electronics_mc.py` (n = 150 per cell) and the Cramér-Rao cross-check:

| Error source (1σ) | Assumed magnitude | Dry-density equivalent (pcf) |
|---|---|---|
| Systematic |Z| residual after cal, per frequency | 0.3 % (baseline) / 1 % (cheap) / 0.1 % (excellent) | dominant term of the 3.3–8.4 / 5.2–12.2 / 2.5–4.2 pcf totals below |
| Systematic phase residual | 0.3° / 1° / 0.1° | as above (phase carries ε′) |
| Bulk soil temperature knowledge | ±1 °C (IR surface) / ±0.2 °C (inserted) | 3.0 / 0.7 |
| Parasitic capacitance, placement-to-placement | ±2 pF | 1–2 |
| Cell constant (geometry) repeatability | ±0.5 % rigid / ±2 % hand-driven | 0.5–0.9 / 2–4 |
| Reference resistor drift | 50 ppm/°C × 30 °C | ≈ 0.15 |
| Contact resistance and double layer (2E only) | 20–400 Ω, 5–100 µF | 2E total 12–22 pcf — disqualifying |

**Totals (SD of ρ_d error, soil perfectly known, T ±1 °C, rigid 4E):** baseline electronics 3.3 (CL) – 8.4 (SP) pcf; cheap 5.2–12.2; excellent 2.5–4.2. With T known to ±0.2 °C and k to ±0.2 %, the analytic floor is 1.2–2.2 pcf.

Reading: **commodity electronics are not the binding constraint, but they are not free either.** Even an excellent front end leaves 2–4 pcf of instrument-side error unless bulk temperature is measured in situ and geometry is controlled to a few tenths of a percent — and all of this sits on top of the calibration-transfer errors in PHYSICS.md §5 (3–8 pcf under ordinary field drift). The nuclear gauge's 0.3–0.5 pcf repeatability has no analogue here.

## 5. Why "the chip measures impedance to 0.5 %" does not mean "the gauge measures density to 0.5 %"

- 0.5 % of |Z| ≈ 0.5 pcf of density *only if* every other lever is frozen (PHYSICS §2.2: density moves |Z| ≈ 1 %/pcf; temperature moves it 2 %/°C; clay 6 %/point).
- The chip's accuracy spec is at its calibration plane; the soil is 150 mm away through pins, cables and a hand-held enclosure.
- Phase accuracy of 0.3° is meaningless when the soil phase itself is 0.5–3° at the frequencies the chip can reach (loss tangent 10–1000).
- Electrochemistry at the pins (polarization, corrosion films) is a time-varying series impedance that only a 4-wire scheme removes, and only for the resistive part.

## 6. V0 bench electronics (off the shelf, < $500)

- EVAL-AD5940BIOZ or AD5940 breakout ($150–200) for 4-wire σ at 1–200 kHz.
- NanoVNA-H4 ($100) for S11 of a coaxial 4-spike probe, 50 kHz–1.5 GHz; extract ε′ from the reflection at 100–500 MHz and/or TDR-transform.
- 10 kΩ NTC thermistor in a hollow pin + any 24-bit ADC breakout ($10).
- Precision 100 Ω/1 kΩ 0.01 % resistors and NP0 capacitors as standards ($20).
- Total ≈ $435–485 including probes, standards and consumables (BOM.md §1).

This is enough to answer the identifiability questions in EXPERIMENT_V0.md; it is not enough to demonstrate a product-grade instrument floor, which needs the direct-sampling channel in §3.

## 7. Unknowns

- AD8302-class detector accuracy at the actual soil load impedances (50–2000 Ω, phase 1–20°): measure.
- Achievable SOL-calibrated repeatability of a NanoVNA-class reflectometer with a 200 mm spike probe: measure.
- Whether a direct-sampling I/Q architecture is judged outside TransTech '101 cl. 11 "reference signal" (counsel).
- Long-term drift of pin contact films (corrosion) over weeks in wet soil.
