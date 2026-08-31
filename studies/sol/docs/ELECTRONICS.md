# Electronics feasibility

## Conclusion

**FACT:** Commodity electronics can generate and digitize the proposed signals for well under the production cost target.  
**INFERENCE:** Electronics are not the feasibility bottleneck. Fixture geometry, contact, measurement volume, soil variability, calibration, and field validation dominate.  
**UNKNOWN:** The actual field-referred uncertainty cannot be inferred from converter resolution or an impedance-AFE data sheet.

## V0 block architecture

```text
Battery / protected USB power
        |
  low-noise analog rails ---- digital/BLE rail
        |                         |
 AD5940 EIS AFE <----SPI---- nRF52840-class MCU/BLE ---- local raw storage
    |       |                    |
 R/C refs   relay matrix         +-- temperature / fixture IDs / operator prompts
    |
 four-terminal soil fixture

Impact force/load cell ---> protection/PGA ---> ADS131M04 simultaneous ADC --+
MEMS accelerometer -----------------------------------------------------------+--> MCU

Heater current monitor ---> ADC
dual thermistor or RTD probes ---> precision ratio/ADC or MAX31865
```

Channels should be electrically quiet and acquired sequentially. Run EM with the actuator disabled; run thermal with known heater energy; run impact after removing fragile thermal probes or on an adjacent zone.

## Impedance channel

### AD5940/AD5941

The [AD5940](https://www.analog.com/en/products/AD5940.html) is the sensible V0 AFE:

- 16-bit ADC with 800 kS/s and 1.6 MS/s modes;
- on-chip excitation and DFT resources;
- high-speed excitation up to 200 kHz;
- 1,000-unit list price starting at $6.15 when reviewed;
- open/short/known-load characterization is practical.

Limits:

- It cannot reproduce the EDGe's advertised sweep to 40 MHz. [EDGe](https://www.humboldtmfg.com/electrical-density-gauge-model-e-edge.html)
- Soil impedance may fall outside a convenient TIA range across saline clay and dry sand; switched current-limiting, gain, and reference ranges are necessary.
- Its nominal converter performance excludes electrode polarization, cable capacitance, relay leakage, EMI, plate/pin geometry, and soil contact.
- A single-ended evaluation board is not a field-ready four-terminal instrument.

### AD5933

The [AD5933](https://www.analog.com/en/products/ad5933.html) is usable for a quick benchtop comparison but is limited to 100 kHz and needs external conditioning outside its native impedance range. It is not favored for the final research fixture.

### DDS plus synchronous ADC

A discrete DDS/DAC, transconductance driver, simultaneous ADC, and digital lock-in could extend flexibility and frequency, but it increases analog design and verification effort. It is a V2 option only if the 100 Hz–200 kHz V0 data show a density-sensitive feature at the frequency boundary.

## Excitation and protection

Design targets, all **ASSUMPTIONS pending bench verification**:

- 50–300 mV RMS soil excitation to limit electrochemical and nonlinear effects;
- programmable current ceiling, initially 1 mA;
- bipolar/zero-mean waveforms and electrode-discharge interval;
- replaceable input protection against ESD and accidental powered conductors;
- no galvanic connection to mains during a soil reading;
- explicit buried-utility warning—the instrument is not a utility locator.

Record the actual source voltage and current at every frequency. A commanded waveform is not proof of delivered excitation in a high-contact-impedance specimen.

## Four-terminal switching, guarding, and grounding

- Use physically separated current and voltage paths to the connector.
- Keep cable shields driven/guarded only where loop stability has been verified.
- Use battery operation and one controlled analog reference point; avoid shield currents through soil.
- Characterize relay/on-resistance, capacitance, charge injection, and leakage in every range.
- Place calibration references behind the same switching path used for the sensor where practical.
- Provide open, short, at least three precision resistors, and two R-C networks spanning the expected complex-impedance range.
- Store raw complex readings and reference readings; never retain only the model output.

## Impact channel

The [ADS131M04](https://www.ti.com/product/ADS131M04) provides four simultaneous 24-bit channels to 64 kS/s. It can acquire force, accelerometer analog output if used, displacement/velocity, and heater current, but its effective resolution will be set by sensor noise, bridge excitation, amplifier recovery, and vibration.

The [IIS3DWB](https://www.st.com/en/mems-and-sensors/iis3dwb.html) offers a 6 kHz bandwidth and 26.7 kS/s digital output. Its ±16 g maximum can saturate on a hard guided impact; V0 should either attenuate mechanically, use a higher-g companion accelerometer, or prove the waveform remains in range. A high-g impact sensor may be needed even if it costs more.

Minimum mechanics/instrumentation:

- guided known mass with repeatable release energy;
- force washer or small load cell in the load path;
- plate accelerometer and optional frame accelerometer;
- travel/end-stop sensor;
- actuator temperature/current monitoring;
- hardware interlock against firing while lifted.

Do not estimate displacement by double-integrating acceleration until drift and initial-condition error are independently checked. Force/contact-time and frequency response are safer V0 observables.

## Thermal channel

The [MAX31865](https://www.analog.com/en/products/max31865.html) supports 2/3/4-wire PT100–PT1000 measurement with a 21 ms maximum conversion. It is adequate for slow heat-pulse curves, but a dual thermistor/precision ADC route may be cheaper and faster.

Critical measurements:

- four-wire heater voltage/current or calibrated series current;
- actual pulse energy, not nominal PWM duty;
- probe separation measured after assembly;
- two temperature channels plus ambient/plate temperature;
- pre-pulse drift and post-pulse recovery;
- insertion-force/depth or a fail flag.

## MCU, BLE, storage, and power

An nRF52840-class MCU provides BLE, timing, and sufficient processing. V0 should save lossless raw data locally and use BLE only for control/metadata. Raw waveforms and spectra are project records; a dropped radio packet must not alter a result.

Power design:

- protected 2-cell Li-ion or LiFePO₄ pack;
- separate low-noise analog regulation and actuator rail;
- current/voltage telemetry;
- brownout-safe transaction log;
- thermal and overcurrent protection;
- no result if reference checks or battery headroom fail.

## Electronics uncertainty budget

The following are design goals, not verified performance:

| Contribution | Bench target | Field concern |
|---|---:|---|
| Gain after reference correction | ≤0.5% | Temperature and range switching |
| Phase after fixture correction | ≤0.3° | Cable motion, contact polarization |
| Frequency/timebase | ≤100 ppm | Negligible versus soil model error |
| Repeat complex-impedance reading on stable R-C load | ≤0.25% magnitude | Does not represent soil repeatability |
| Repeat soil fixture reading after full reposition | ≤2% magnitude target | Likely contact/heterogeneity dominated |
| Force scale | ≤1% after calibration | Load path, side load, temperature |
| Impact energy | ≤1% coefficient of variation | Seating and actuator wear |
| Thermal pulse energy | ≤0.5% | Heat loss and probe contact dominate |
| Temperature | ≤0.2 °C | Gradients more important than sensor IC |

Even if the electronics meet every row, dry-density error can remain many pcf because the mapping from observables to state is the dominant uncertainty.

## Bench acceptance tests before soil

1. Open/short/R-C sweep across temperature and battery state.
2. Replace cables and repeat to expose fixture correction fragility.
3. Common-mode and 50/60 Hz injection test.
4. Saline resistor/capacitor phantom with known geometry.
5. Force calibration at five loads before/after 1,000 impacts.
6. Drop/release repeatability on a steel/anvil reference.
7. Thermal pulse in a homogeneous reference block with remounting.
8. Raw-data checksum, power-loss recovery, and calibration-ID traceability.

Only after those tests pass should variance observed in soil be attributed to soil physics.

