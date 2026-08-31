# Density uncertainty budgets

> **ASSUMPTION:** First-order, independent, one-sigma uncertainties at one representative state. Correlated bias and sampling mismatch are omitted, so these budgets are optimistic.

## Direct mass-volume-moisture route

| route                       | contributor       |   one_sigma_relative_percent |   density_sigma_kgm3 |   density_sigma_pcf |   variance_share_percent |
|:----------------------------|:------------------|-----------------------------:|---------------------:|--------------------:|-------------------------:|
| direct mass-volume-moisture | wet mass          |                        0.111 |                1.818 |               0.114 |                    0.516 |
| direct mass-volume-moisture | hole volume       |                        1.500 |               24.545 |               1.532 |                   93.962 |
| direct mass-volume-moisture | gravimetric water |                        0.364 |                5.950 |               0.371 |                    5.522 |
| direct mass-volume-moisture | COMBINED RSS      |                        1.547 |               25.322 |               1.581 |                  100.000 |

The direct route measures the defining quantities. Its dominant low-cost problem is normally hole volume, not scale resolution.

## Thermal heat-capacity inversion

| route                           | contributor                |   input_one_sigma |   sensitivity_kgm3_per_input_unit |   density_sigma_kgm3 |   density_sigma_pcf |   variance_share_percent |
|:--------------------------------|:---------------------------|------------------:|----------------------------------:|---------------------:|--------------------:|-------------------------:|
| thermal heat-capacity inversion | volumetric heat capacity C |         43820.914 |                             0.001 |               54.776 |               3.420 |                   27.515 |
| thermal heat-capacity inversion | volumetric water theta     |             0.010 |                         -5215.595 |               52.156 |               3.256 |                   24.946 |
| thermal heat-capacity inversion | solid heat capacity c_s    |            32.000 |                            -2.250 |               72.000 |               4.495 |                   47.539 |
| thermal heat-capacity inversion | COMBINED RSS               |           nan     |                           nan     |              104.425 |               6.519 |                  100.000 |

## Thermal input precision needed for a combined 1.0 pcf target

| input                      |   maximum_one_sigma |   required_relative_percent |
|:---------------------------|--------------------:|----------------------------:|
| volumetric heat capacity C |           7398.6113 |                      0.3377 |
| volumetric water theta     |              0.0018 |                      0.9851 |
| solid heat capacity c_s    |              4.1103 |                      0.5138 |

Thermal sensing adds genuinely independent mass-sensitive information, but the inverse calculation amplifies errors in volumetric water and mineral heat capacity. It is therefore a valuable V0 experiment and a weak basis for promising a universal field gauge.
