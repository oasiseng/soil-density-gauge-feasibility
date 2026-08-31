# Synthetic identifiability results

> **ASSUMPTION / LIMITATION:** These are outcomes of an explicitly synthetic forward model. They identify likely failure modes and experiments; they do not validate an instrument or establish field accuracy.

## Pooled random split

| validation          | held_out_soil   | feature_set           |   mae_kgm3 |   rmse_kgm3 |   rmse_pcf |   bias_kgm3 |    r2 |
|:--------------------|:----------------|:----------------------|-----------:|------------:|-----------:|------------:|------:|
| pooled random split | none            | EM + thermal + impact |     49.514 |      61.569 |      3.844 |      -0.603 | 0.861 |
| pooled random split | none            | EM + impact           |     49.518 |      61.676 |      3.850 |      -0.683 | 0.860 |
| pooled random split | none            | EM + thermal          |     97.291 |     118.972 |      7.427 |      -6.765 | 0.480 |
| pooled random split | none            | EM + temperature      |     99.546 |     121.589 |      7.591 |      -8.092 | 0.456 |
| pooled random split | none            | EM only               |    100.107 |     122.586 |      7.653 |      -7.302 | 0.447 |

## Leave-one-soil-out mean

| feature_set           |   mae_kgm3 |   rmse_kgm3 |   rmse_pcf |     r2 |
|:----------------------|-----------:|------------:|-----------:|-------:|
| EM + impact           |     72.408 |      86.028 |      5.371 |  0.273 |
| EM + thermal + impact |     73.636 |      87.529 |      5.464 |  0.239 |
| EM + temperature      |    113.056 |     137.570 |      8.588 | -0.852 |
| EM + thermal          |    111.161 |     138.035 |      8.617 | -0.915 |
| EM only               |    114.785 |     139.372 |      8.701 | -0.919 |

## Project-specific calibration mean

| feature_set           |   mae_kgm3 |   rmse_kgm3 |   rmse_pcf |    r2 |
|:----------------------|-----------:|------------:|-----------:|------:|
| EM + impact           |     27.520 |      35.217 |      2.199 | 0.888 |
| EM + thermal + impact |     27.483 |      35.312 |      2.204 | 0.887 |
| EM + thermal          |     85.339 |     102.076 |      6.372 | 0.063 |
| EM only               |     88.044 |     103.727 |      6.475 | 0.033 |
| EM + temperature      |     88.432 |     104.176 |      6.503 | 0.024 |

## Closest materially different EM pair

|   em_rms_noise_units | soil_a     | soil_b     |   rho_d_a_kgm3 |   rho_d_b_kgm3 |   density_gap_kgm3 |   density_gap_pcf |   water_a_percent |   water_b_percent |   temperature_a_c |   temperature_b_c |   pore_ec_a_sm |   pore_ec_b_sm |
|---------------------:|:-----------|:-----------|---------------:|---------------:|-------------------:|------------------:|------------------:|------------------:|------------------:|------------------:|---------------:|---------------:|
|                0.826 | silty_sand | sandy_silt |       1910.404 |       1800.581 |            109.823 |             6.856 |            12.236 |            12.373 |            41.744 |            35.688 |          0.086 |          0.122 |
|                0.826 | sandy_silt | silty_sand |       1800.581 |       1910.404 |            109.823 |             6.856 |            12.373 |            12.236 |            35.688 |            41.744 |          0.122 |          0.086 |
|                0.904 | clean_sand | silty_sand |       1930.409 |       1746.649 |            183.760 |            11.472 |             8.602 |            17.477 |            39.672 |             7.255 |          1.012 |          0.634 |
|                0.904 | silty_sand | clean_sand |       1746.649 |       1930.409 |            183.760 |            11.472 |            17.477 |             8.602 |             7.255 |            39.672 |          0.634 |          1.012 |
|                0.914 | silty_sand | clean_sand |       1698.181 |       1873.431 |            175.250 |            10.940 |             4.535 |             3.033 |            21.002 |            37.578 |          0.267 |          0.548 |

## Local EM sensitivity attack

| perturbation                |   mean_response_rms_noise_units |   mean_cosine_with_density |   maximum_cosine_with_density |
|:----------------------------|--------------------------------:|---------------------------:|------------------------------:|
| pore EC +10%                |                           2.759 |                      0.995 |                         1.000 |
| water +0.5 percentage point |                           2.618 |                      1.000 |                         1.000 |
| temperature +1 C            |                           0.987 |                      0.995 |                         1.000 |
| density +10 kg/m3           |                           0.639 |                      1.000 |                         1.000 |
| contact factor +5%          |                           0.171 |                     -0.560 |                        -0.526 |

The median five-parameter normalized Jacobian condition number is 181,584. In this stress-test model, water, pore EC, and temperature perturbations move the EM vector in almost the same local direction as density. The magnitude and condition number are model-dependent; the near-collinearity is the experimental target.

## Interpretation

- A pooled random split can reward a model for identifying soil family rather than resolving density changes within a material.
- Leave-one-soil-out error is the relevant attack on a universal calibration.
- Project-specific calibration asks the narrower, ASTM-like question: can the sensor track states of a known material after physical references exist?
- Thermal and impact channels add independent equations, but their nuisance variables (solid heat capacity, probe spacing/contact, suction, support layer, stress state) remain calibration variables.
- A close pair is not proof that real instruments are indistinguishable. It is a concrete recipe for adversarial physical specimens that the V0 experiment must include.

Full results: `identifiability_metrics.csv`, `degenerate_pairs.csv`, and `sensitivity_jacobian.csv`.
