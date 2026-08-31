# Source register and evidence labels

**Research cut-off:** 2026-08-31  
**Scope:** feasibility of a sub-$1,500 non-nuclear compacted-soil instrument.

This repository uses four labels:

- **FACT** — directly supported by a cited source or a governing identity.
- **INFERENCE** — reasoned conclusion from facts; not directly established by a source.
- **ASSUMPTION** — chosen value or model premise that must be tested.
- **UNKNOWN** — consequential question not resolved by the available evidence.

Paywalled standards are cited to ASTM's current official pages. Public summaries and historical editions were used only to identify likely implementation questions. A purchased, controlled copy of the current standard is required before claiming test-method conformity.

## Current standards

| Standard | Current source used | Relevance |
|---|---|---|
| ASTM D7830/D7830M-25 | [ASTM official page](https://store.astm.org/d7830_d7830m-25.html) | Surface electrical-impedance workflow for in-place density and water content; updated 2025-03-04 |
| ASTM D1556/D1556M-24 | [ASTM official page](https://store.astm.org/d1556_d1556m-24.html) | Sand-cone in-place density reference |
| ASTM D6938-23 | [ASTM official page](https://store.astm.org/standards/d6938) | Nuclear in-place density and water-content reference |
| ASTM D698-12(2021) | [ASTM official page](https://store.astm.org/standards/d698) | Standard-effort laboratory compaction curve |
| ASTM D1557-12(2021) | [ASTM official page](https://store.astm.org/standards/d1557) | Modified-effort laboratory compaction curve |
| ASTM D3740-26 | [ASTM geotechnical standards index](https://store.astm.org/products-services/standards-and-publications/standards/geotechnical-engineering-standards.html) | Minimum requirements for agencies engaged in soil and rock testing |
| ASTM D6780/D6780M-26 | [ASTM official page](https://store.astm.org/d6780_d6780m-26.html) | TDR field water content and density with soil-specific calibration |
| ASTM D7698-21 | [ASTM official page](https://store.astm.org/d7698-21.html) | In-place estimation using direct-current biased AC impedance with driven probes |
| ASTM D8153-22 | [ASTM official page](https://store.astm.org/d8153-22.html) | Dielectric volumetric-water measurement; independent bulk density is needed for dry density/gravimetric water |
| ASTM D2937-24 | [ASTM official page](https://store.astm.org/d2937-24.html) | Drive-cylinder direct density, with material limitations |
| ASTM D4959-24 | [ASTM official page](https://store.astm.org/standards/d4959) | Rapid direct-heating water content; D2216 controls disputed/borderline cases |
| ASTM D5080-20 | [ASTM official page](https://store.astm.org/d5080-20.html) | Rapid one-point/two-point field compaction relation for suitable soils |
| ASTM D7380/D7380M-21 | [ASTM official page](https://store.astm.org/d7380_d7380m-21.html) | DCP strength index; not a direct density measurement |
| ASTM D6758-18 | [ASTM official page](https://store.astm.org/standards/d6758) | Soil stiffness by electro-mechanical method; density relationship is material/moisture/procedure specific |
| ASTM D5874-24 | [ASTM official page](https://store.astm.org/d5874-24.html) | Clegg impact value; strength/stiffness, not density |
| ASTM E2583 | [ASTM official page](https://store.astm.org/standards/e2583) | Light-weight deflectometer measurement |

## Independent field evidence

- **FACT:** A seven-soil U.S. Army comparison found calibration-dependent electrical-gauge performance and recommended sand cone as the only tested volume-replacement method for routine QC/QA. [ERDC/GSL TR-13-27 (2013)](https://usace.contentdm.oclc.org/digital/api/collection/p266001coll1/id/4380/download)
- **FACT:** In a six-soil study, within-soil dry-density relationships for an electrical CASE device were often weak even when pooled relationships looked stronger; the low-activity nuclear eGauge was preferred. [ERDC/GSL TR-16-28 (2016)](https://troxlerlabs.com/wp-content/uploads/2023/07/USArmyEGaugeReport.pdf)
- **FACT:** A photogrammetric hole-volume study obtained promising pooled relationships but, after outlier removal, reported standard deviations of about 3.6 pcf against nuclear and 4.3 pcf against sand cone; plane selection and underestimated volume were major failure modes. [ERDC TR-18-6 (2018)](https://upload.wikimedia.org/wikipedia/commons/5/5f/A_photogrammetric_method_for_obtaining_soil_density_-_USACE-p266001coll1-7771.pdf)
- **FACT:** Vermont's comparison found non-nuclear instruments could have modest average differences while still producing consequential outliers. [VTrans final report](https://vtrans.vermont.gov/sites/aot/files/highway/documents/materialsandresearch/completedprojects/AOT-Non-NuclearCompactionGaugeComparisonStudy-FinalReport.pdf)
- **FACT:** The SDG 200 manufacturer describes soil-model inputs, a standardization plate, and periodic calibration; it says the instrument conforms to D7830, not that ASTM approves products. [SDG 200 product page](https://transtechsys.com/products/sdg200) and [manual](https://transtechsys.com/pdf/SDG200Manual.pdf)
- **FACT:** Humboldt currently lists the EDGe starter configuration at $10,780, with separate field and laboratory components. [EDGe product page](https://www.humboldtmfg.com/electrical-density-gauge-model-e-edge.html)
- **FACT:** Troxler's eGauge combines a low-activity radiation density channel with a separate electromagnetic moisture channel; it is not an all-electrical density gauge. [Troxler 4590](https://troxlerlabs.com/egauge-model-4590-soil-density-gauge/)

## Physics and multi-sensor evidence

- **FACT:** Topp's empirical dielectric relationship estimates volumetric water, not dry density. [Topp et al. (1980)](https://agupubs.onlinelibrary.wiley.com/doi/pdf/10.1029/WR016i003p00574)
- **FACT:** Bulk electrical conductivity depends on water, pore-water salinity, porosity/structure, particle shape, clay surface conduction, and temperature. [Friedman (2005)](https://www.sciencedirect.com/science/article/pii/S0168169904001255)
- **FACT:** Electrode contact impedance can materially affect spectral measurements; four-terminal acquisition reduces, but does not make field coupling disappear. [Günther et al. (2013)](https://academic.oup.com/gji/article/193/1/187/735167)
- **FACT:** A heat-pulse/TDR study reported density RMSE around 0.12 Mg/m³ while maintaining water estimates in saline conditions; this is roughly 7.5 pcf, not near-boundary acceptance precision. [Peng et al. (2022)](https://clst.cau.edu.cn/module/download/downfile.jsp?classid=0&filename=ebe1c6b28f4f4773a2791bb6d7eeea7e.pdf)
- **FACT:** A recent compaction-inference study used a large instrumented testbed and LWD-scale deflection data; it was not evidence that a tiny impact puck universally measures density. [Ghorbani and Kodikara DOI](https://doi.org/10.1016/j.compgeo.2024.106543) and [open follow-on description](https://link.springer.com/article/10.1007/s00366-025-02108-0)
- **FACT:** A 2025 proximal-sensor fusion study used agricultural samples and pXRF plus electrical sensors; its individual-soil errors were not construction acceptance precision. [Rodas Arano et al. (2025)](https://www.sciencedirect.com/science/article/pii/S016816992500715X)
- **FACT:** Predicting laboratory MDD/OMC from gradation and Atterberg limits does not measure the field state. [Senturk et al. (2025)](https://link.springer.com/article/10.1007/s12665-025-12328-8)

## Electronics sources

- [AD5940 product page](https://www.analog.com/en/products/AD5940.html) — 16-bit ADC, DFT engine, high-speed excitation to 200 kHz, 1,000-unit list price starting at $6.15.
- [AD5933 product page](https://www.analog.com/en/products/ad5933.html) — 100 kHz impedance converter with range-conditioning limitations.
- [ADS131M04 product page](https://www.ti.com/product/ADS131M04) — four simultaneous 24-bit channels to 64 kS/s for impact-force/response acquisition.
- [IIS3DWB product page](https://www.st.com/en/mems-and-sensors/iis3dwb.html) — 6 kHz bandwidth, 26.7 kS/s vibration accelerometer; [ST store](https://estore.st.com/en/products/mems-and-sensors/accelerometers/iis3dwb.html) listed $15.94 at 500 units when reviewed.
- [MAX31865 product page](https://www.analog.com/en/products/max31865.html) — RTD interface, 1,000-unit list price starting at $4.52.

## Patent sources

Patent status and expiration dates below are search indications, not legal conclusions. The claim-oriented analysis is in `PATENT_LANDSCAPE.md`.

- [US6963205B2](https://patents.google.com/patent/US6963205B2/en)
- [US7219024B2](https://patents.google.com/patent/US7219024B2/en)
- [US10161893B2](https://patents.google.com/patent/US10161893B2/en)
- [US11268922B2](https://patents.google.com/patent/US11268922B2/en)
- [US11680920B2](https://patents.google.com/patent/US11680920B2/en)
- [US12560565B2](https://patents.google.com/patent/US12560565B2/en)
- [US12411101B2](https://patents.google.com/patent/US12411101B2/en)
- [US11041796B2](https://patents.google.com/patent/US11041796B2/en)
- [US11592432B2](https://patents.google.com/patent/US11592432B2/en)
- [US9863900B2](https://patents.google.com/patent/US9863900B2/en)
- [US10324052B2](https://patents.google.com/patent/US10324052B2/en)
- [US9465061B2](https://patents.google.com/patent/US9465061B2/en)
- [US10330616B2](https://patents.google.com/patent/US10330616B2/en)
- [US10527570B2](https://patents.google.com/patent/US10527570B2/en)
- [US12241885B2](https://patents.google.com/patent/US12241885B2/en)
- [US9273951B2](https://patents.google.com/patent/US9273951B2/en)
- [US10125464B2](https://patents.google.com/patent/US10125464B2/en)

