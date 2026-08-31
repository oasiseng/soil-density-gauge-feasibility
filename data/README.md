# data/ — experimental results (empty until someone runs the experiment)

This folder is the landing place for results of the V0 experiment in `../OPEN_QUESTIONS.md`. Nothing here yet is measured; the two studies are analytical. If you run any part of the experiment, add your data here in the schema below and open an issue with the gate table filled in. Negative results are as welcome as positive ones.

## Layout

```
data/
  <campaign-id>/                 e.g. 2027-03_acme-lab_SP-SM-CL
    README.md                    who, where, when, equipment, soils, deviations from protocol
    specimens.csv                one row per prepared specimen (ground truth)
    readings_eis.csv             one row per (specimen, mount, frequency)
    readings_rf.csv              one row per (specimen, mount, frequency)   [NanoVNA / TDR channel]
    readings_thermal.csv         one row per (specimen, mount, pulse)
    readings_impact.csv          one row per (specimen, mount, drop)
    calibration/                 Proctor curves, index tests, reference standards (open/short/load) readings
    raw/                         instrument-native files, untouched
```

## specimens.csv

| column | unit | notes |
|---|---|---|
| specimen_id | — | unique |
| soil_id | — | links to campaign README soil table (USCS, gradation, LL/PL, Gs, mineralogy if known) |
| state_type | — | `calibration_mold`, `core`, `perturb_ec`, `perturb_T`, `perturb_fines`, `relative_increment`, `remount` |
| target_rc_pct, target_w_pct | % | design targets |
| mold_volume_cm3 | cm³ | or drive-cylinder volume |
| wet_mass_g_before, wet_mass_g_after | g | |
| w_oven_pct | % | ASTM D2216, representative material |
| rho_wet_kgm3, rho_d_kgm3 | kg/m³ | computed |
| proctor_mdd_kgm3, proctor_omc_pct, proctor_method | | D698/D1557 A/B/C |
| rc_pct | % | rho_d / mdd |
| pore_water_ec_Sm, mix_water_ec_Sm | S/m | at 25 °C |
| T_soil_C_50mm, T_soil_C_100mm, T_soil_C_150mm, T_surface_IR_C | °C | |
| fines_pct_blend | % | for fines-perturbation specimens |
| prep_notes | — | compaction method, layers, time since compaction |

## readings_eis.csv (four-terminal, AD5940-class)

| column | unit |
|---|---|
| specimen_id, mount_id, sweep_id | — |
| electrode_config | e.g. `wenner_a100`, `wenner_a150`, `2E_P1P4` |
| f_Hz | Hz |
| Z_mag_ohm, Z_phase_deg | Ω, ° |
| contact_R_ohm_P1..P4 | Ω (from permutation checks) |
| k_cell_m | m (geometric cell constant, from standards) |
| T_board_C | °C |

## readings_rf.csv (S11 / TDR channel)

specimen_id, mount_id, f_Hz, S11_re, S11_im (after SOL calibration at the probe reference plane), Ka_apparent (if TDR-transformed), notes.

## readings_thermal.csv (dual-needle heat pulse)

specimen_id, mount_id, pulse_id, needle_spacing_mm, pulse_energy_J, pulse_duration_s, dT_max_K, t_max_s, fitted_C_v_Jm3K, fitted_k_WmK, T_initial_C.

## readings_impact.csv

specimen_id, mount_id, drop_id, mass_kg, drop_height_mm, plate_diameter_mm, F_peak_N, a_peak_ms2, deflection_um (integrated), contact_time_ms, E_LWD_MPa (if computed, method stated), tilt_deg.

## Reduced results

Add `results_<channel>.csv` with per-specimen predicted rho_d and w for each calibration regime (project-specific, leave-one-soil-out, pooled), so others can recompute the metrics with `studies/fable/analysis/acceptance_stats.py::validation_stats` and Sol's `identifiability.py`.
