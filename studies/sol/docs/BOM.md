# Prototype BOM and commercial economics

## Cost basis

Prices are planning estimates in U.S. dollars as of 2026-08-31, not quotations. Official anchor prices reviewed include:

- [AD5940](https://www.analog.com/en/products/AD5940.html): starting at $6.15 at 1,000 units;
- [MAX31865](https://www.analog.com/en/products/max31865.html): starting at $4.52 at 1,000 units;
- [IIS3DWB](https://estore.st.com/en/products/mems-and-sensors/accelerometers/iis3dwb.html): $15.94 at 500 units when reviewed;
- [STM32G0 example](https://www.digikey.com/en/product-highlight/s/stmicroelectronics/stm32-g0): low-single-digit dollars in quantity;
- [ADS131M04](https://www.ti.com/product/ADS131M04): four-channel simultaneous 24-bit ADC; obtain a production quote.

Mechanical, load-sensor, assembly, and enclosure values are **ASSUMPTIONS** requiring vendor quotes.

## V0 bench prototype

Purpose: answer the identifiability question; no field enclosure or acceptance result.

| Item | Planning cost | Notes |
|---|---:|---|
| AD5940 evaluation board/system | $140 | Price allowance; verify current distributor quote |
| Four-terminal pin jig, cable, replaceable pins | $40 | Fabricated in-house |
| Open/short/R-C references and shield box | $20 | 0.1% resistors, C0G capacitors, connectors |
| Guided impact mass/plate/solenoid mechanics | $50 | Low-energy research mechanism |
| Force/load sensor | $25 | Commodity V0 sensor; calibrate independently |
| Wideband/high-g accelerometer module | $30 | IIS3DWB or appropriate higher-g alternative |
| Simultaneous ADC/amplifier module | $35 | ADS131M04-class or existing DAQ |
| Dual-needle heater/temperature module | $40 | Heater, probes, bridge/RTD/thermistor electronics |
| MCU/BLE/raw-data logger | $20 | Development board + microSD |
| Battery, protection, regulators | $25 | Separate actuator/analog rails |
| Fixtures, connectors, sacrificial parts | $45 | Includes iteration allowance |
| **Estimated total** | **$470** | Excludes laptop, oven, scale, Proctor equipment, and labor |

**INFERENCE:** The <$500 V0 target is possible only with in-house fabrication, commodity modules, and existing laboratory ground-truth equipment. A comfortable purchasing contingency makes the realistic first-order range $470–$650.

## V1 field research prototype

| Item | Planning cost | Notes |
|---|---:|---|
| Custom EIS PCB including AD5940, ranges, protection, references | $45 | Low-volume assembled board |
| Replaceable electrode/plate fixture | $35 | No patented product geometry assumed |
| Impact mechanics/guard | $45 | Guided mass or actuator |
| Force sensor/load path | $30 | Temperature/side-load characterized |
| Acceleration/vibration sensors | $25 | May need high-g plus low-noise channels |
| Simultaneous force ADC and analog conditioning | $20 | Low-volume cost |
| Thermal probe/heater/temperature electronics | $35 | Ruggedness is unproven |
| MCU/BLE/storage/RTC | $18 | Raw local storage mandatory |
| Auxiliary temperature/tilt/contact sensors | $10 | Detection channels |
| Battery, charger, power protection | $30 | Field-replaceable pack preferred |
| Enclosure, machined plate, seals, guards | $95 | Largest uncertainty |
| PCB assembly, harnesses, connectors | $55 | Low-volume labor |
| Calibration standards/accessories | $15 | R-C loads and mechanical/thermal checks |
| **Estimated total** | **$458** | Excludes engineering, calibration labor, and ground truth |

The V1 target is barely plausible. Rugged thermal needles, safe impact mechanics, and low-volume enclosure work are the likely overruns.

## Production BOM at meaningful quantity

Planning basis: about 1,000 units/year and a hybrid EM + impact + thermal configuration.

| Item | Low plan | Credible range | Risk |
|---|---:|---:|---|
| Impedance AFE | $6 | $6–10 | Low |
| MCU/BLE | $8 | $6–12 | Low |
| Force ADC/analog | $12 | $10–20 | Medium |
| Accelerometers | $16 | $12–28 | Saturation may require two devices |
| Force sensor | $18 | $15–35 | Calibration and rugged load path |
| Thermal sensor/heater | $15 | $12–35 | Probe replacement/contact |
| Actuator/impact mechanics | $25 | $22–50 | Wear, guarding, tolerance |
| Electrodes/plate/wear parts | $28 | $20–45 | IP-compatible geometry unknown |
| Main PCB/passives/memory | $22 | $18–35 | Protection/switching can grow |
| Battery/charger/power | $18 | $16–30 | Certification and replacement |
| Enclosure/mechanical parts | $50 | $45–90 | Volume/tooling assumption |
| Connectors/seals/harness | $12 | $10–25 | Field durability |
| Assembly and end-of-line calibration | $30 | $25–55 | Calibration time governs |
| Packaging/accessories | $10 | $8–18 | Low |
| Scrap/warranty reserve in COGS | $18 | $12–30 | UNKNOWN before reliability data |
| **Total** | **$288** | **$237–$518** | <$300 is possible, not bankable |

An EM-only surface instrument could have much lower BOM, but that is the architecture with the weakest universal-density physics and highest reviewed patent exposure.

## Costs incumbents are actually carrying

The thousands-of-dollars incumbent price is not explained by an impedance chip:

- low annual unit volume and distributor margin;
- calibration equipment, standards, certificates, and annual service;
- soil-lab and field-validation programs;
- ruggedized mechanics, connectors, transport cases, and repair inventory;
- firmware/model maintenance and traceable reports;
- operator training and technical support;
- warranty/returns and replacement units;
- agency evaluation and standards participation;
- product liability and insurance;
- patents/licenses and enforcement/defense;
- sales demonstrations and long purchasing cycles.

Examples: Humboldt listed the EDGe starter configuration at [$10,780](https://www.humboldtmfg.com/electrical-density-gauge-model-e-edge.html), while Troxler's [4590](https://troxlerlabs.com/egauge-model-4590-soil-density-gauge/) contains a low-activity nuclear density channel and carries a different regulatory/service burden.

## $999 retail stress test

Illustrative direct-sale unit economics:

| Per-unit item | Planning allowance |
|---|---:|
| Retail revenue | $999 |
| Hybrid production COGS | -$300 |
| Freight/payment/fulfillment | -$55 |
| Calibration certificate and QA labor | -$80 |
| Warranty/returns reserve beyond BOM | -$70 |
| Support/training allowance | -$100 |
| Software/cloud/data operations | -$20 |
| Product liability/compliance allocation | -$40 |
| Sales/marketing allocation, direct | -$75 |
| **Contribution before R&D and company overhead** | **$259** |

A reseller margin of 25–40% would consume or exceed that contribution. At $999, the product must be direct-sale, low-support, easily self-checking, and inexpensive to calibrate. Those assumptions conflict with a new safety-sensitive measurement category.

**Economic conclusion:** $1,499 is a more credible floor for a supported hybrid research/screening instrument. $999 can work for a simplified advisory device or service-subsidized hardware, but not yet for an acceptance instrument with defensible validation, support, and channel sales. The <$300 production BOM is a stretch goal, not the reason to build.

