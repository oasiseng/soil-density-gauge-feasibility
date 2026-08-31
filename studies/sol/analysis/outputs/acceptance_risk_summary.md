# Statistical acceptance risk

> **ASSUMPTION:** Gaussian, unbiased errors; 120 pcf Proctor MDD; 0.5 percentage-point Proctor-reference uncertainty. Real field errors may be skewed, heteroscedastic, soil-dependent, and biased, so physical validation must use empirical prediction intervals.

## Single-reading scenarios

| scenario                   |   readings |   repeatable_sigma_pcf |   irreducible_sigma_pcf |   proctor_sigma_percent_rc |   combined_sigma_percent_rc |   false_pass_at_true_94_percent |   false_fail_at_true_96_percent |   guard_band_percent_for_5pct_false_pass_at_94 |   false_fail_at_true_96_with_guard |
|:---------------------------|-----------:|-----------------------:|------------------------:|---------------------------:|----------------------------:|--------------------------------:|--------------------------------:|-----------------------------------------------:|-----------------------------------:|
| aspirational laboratory    |          1 |                  0.700 |                   0.300 |                      0.500 |                       0.808 |                           0.108 |                           0.108 |                                          0.329 |                              0.203 |
| tight field target         |          1 |                  1.500 |                   0.700 |                      0.500 |                       1.467 |                           0.248 |                           0.248 |                                          1.413 |                              0.611 |
| credible low-cost target   |          1 |                  2.500 |                   1.200 |                      0.500 |                       2.364 |                           0.336 |                           0.336 |                                          2.889 |                              0.788 |
| photogrammetry-like spread |          1 |                  4.000 |                   2.000 |                      0.500 |                       3.760 |                           0.395 |                           0.395 |                                          5.185 |                              0.867 |
| thermal literature scale   |          1 |                  7.000 |                   3.000 |                      0.500 |                       6.366 |                           0.438 |                           0.438 |                                          9.471 |                              0.908 |

## Required combined precision with an unguarded 95% threshold

|   true_failing_rc_percent |   maximum_false_pass_probability |   required_combined_sigma_percent_rc |   equivalent_sigma_pcf_at_120_pcf_mdd |
|--------------------------:|---------------------------------:|-------------------------------------:|--------------------------------------:|
|                    94.000 |                            0.050 |                                0.608 |                                 0.730 |
|                    93.000 |                            0.010 |                                0.860 |                                 1.032 |
|                    92.000 |                            0.001 |                                0.971 |                                 1.165 |

## Three-way decision zones

|   combined_sigma_percent_rc |   automatic_fail_if_estimate_below_percent |   automatic_pass_if_estimate_above_percent |   inconclusive_band_width_percent_rc |
|----------------------------:|-------------------------------------------:|-------------------------------------------:|-------------------------------------:|
|                       0.600 |                                     93.824 |                                     96.176 |                                2.352 |
|                       1.000 |                                     93.040 |                                     96.960 |                                3.920 |
|                       1.500 |                                     92.060 |                                     97.940 |                                5.880 |
|                       2.000 |                                     91.080 |                                     98.920 |                                7.840 |
|                       3.000 |                                     89.120 |                                    100.880 |                               11.760 |

## Decision implication

A point estimate followed by a hard PASS at 95.0% is unsafe unless combined instrument, sampling, and Proctor uncertainty is exceptionally small. Replication reduces only repeatable noise; it does not average away wrong soil models, bias, support-layer effects, or Proctor mismatch. A credible early product therefore needs PASS / FAIL / INCONCLUSIVE logic and physical reference testing inside the inconclusive band.
