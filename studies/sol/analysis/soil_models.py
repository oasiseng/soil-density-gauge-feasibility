"""Synthetic compacted-soil forward models used for feasibility experiments.

These models are deliberately transparent and deliberately incomplete.  They are
not calibration equations and must not be used to calculate field density.  Their
purpose is to expose confounding, sensitivity, and validation requirements before
hardware is designed.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np
import pandas as pd


EPSILON_0 = 8.8541878128e-12  # F/m
RHO_WATER = 998.2  # kg/m3 near room temperature
WATER_HEAT_CAPACITY = 4180.0  # J/(kg K)
FREQUENCIES_HZ = np.asarray([100, 300, 1_000, 3_000, 10_000, 30_000, 100_000, 200_000], dtype=float)


@dataclass(frozen=True)
class SoilFamily:
    name: str
    rho_s: float
    rho_d_max: float
    omc: float
    eps_s: float
    clay_fraction: float
    surface_conductivity: float
    solid_heat_capacity: float
    modulus_scale_mpa: float


SOIL_FAMILIES = (
    SoilFamily("clean_sand", 2_650, 1_920, 0.095, 4.2, 0.02, 0.0015, 760, 72),
    SoilFamily("silty_sand", 2_665, 1_980, 0.110, 4.6, 0.08, 0.0080, 790, 62),
    SoilFamily("sandy_silt", 2_680, 1_830, 0.150, 5.0, 0.18, 0.0250, 820, 48),
    SoilFamily("lean_clay", 2_710, 1_730, 0.195, 5.5, 0.35, 0.0700, 850, 34),
    SoilFamily("fat_clay", 2_730, 1_610, 0.245, 6.0, 0.55, 0.1500, 880, 24),
)


def family_by_name(name: str) -> SoilFamily:
    return next(family for family in SOIL_FAMILIES if family.name == name)


def _water_permittivity(temperature_c: np.ndarray) -> np.ndarray:
    """Simple low-frequency real-water-permittivity temperature approximation."""
    return np.clip(87.9 - 0.36 * temperature_c, 70.0, 86.0)


def _temperature_conductivity_factor(temperature_c: np.ndarray) -> np.ndarray:
    return np.exp(0.020 * (temperature_c - 25.0))


def forward_observables(frame: pd.DataFrame, add_noise: bool, seed: int = 0) -> pd.DataFrame:
    """Return phase-state variables and synthetic EM, thermal, and impact signals.

    EM response uses CRIM-style phase mixing, an explicit clay-polarization term,
    Archie-like pore conduction plus surface conduction, and a series contact
    impedance.  This is a stress-test model, not a claim that one equivalent
    circuit describes all compacted soils.
    """
    out = frame.copy()
    rng = np.random.default_rng(seed)

    rho_d = out["rho_d_kgm3"].to_numpy(float)
    water = out["water_mass_fraction"].to_numpy(float)
    temperature = out["temperature_c"].to_numpy(float)
    pore_ec = out["pore_water_ec_sm"].to_numpy(float)
    rho_s = out["rho_s_kgm3"].to_numpy(float)
    eps_s = out["eps_s"].to_numpy(float)
    clay = out["clay_fraction"].to_numpy(float)
    surface_ec = out["surface_conductivity_sm"].to_numpy(float)
    contact = out["contact_factor"].to_numpy(float)

    porosity = 1.0 - rho_d / rho_s
    theta = water * rho_d / RHO_WATER
    saturation = np.clip(theta / porosity, 0.0, 0.995)
    air_fraction = np.maximum(porosity - theta, 0.0)
    eps_water = _water_permittivity(temperature)

    out["porosity"] = porosity
    out["theta_m3m3"] = theta
    out["degree_saturation"] = saturation
    out["wet_density_kgm3"] = rho_d * (1.0 + water)
    out["relative_compaction"] = rho_d / out["rho_d_max_kgm3"].to_numpy(float)

    # High-frequency CRIM baseline.  Density enters through solid/air fractions;
    # water normally dominates the permittivity contrast.
    root_eps = (
        (1.0 - porosity) * np.sqrt(eps_s)
        + theta * np.sqrt(eps_water)
        + air_fraction
    )
    eps_crim = root_eps**2

    # Frequency dispersion from clay/interfacial polarization.  Parameters are
    # intentionally varied with salinity to create realistic non-uniqueness.
    relaxation_hz = 1_500.0 * (1.0 + 8.0 * clay) * (1.0 + 0.6 * np.sqrt(pore_ec))
    polarization_strength = clay * (18.0 + 20.0 * saturation) * (1.0 + 0.25 * np.log1p(10 * pore_ec))

    # Bulk conduction: pore conduction plus a clay/surface pathway.
    bulk_ec = (
        pore_ec * np.power(np.maximum(porosity, 0.05), 1.65) * np.power(np.maximum(saturation, 0.02), 1.9)
        + surface_ec * (0.25 + 0.75 * saturation)
    ) * _temperature_conductivity_factor(temperature)
    out["bulk_ec_sm"] = bulk_ec

    # A nominal four-terminal cell factor.  Four-terminal acquisition suppresses
    # lead/electrode resistance, but field geometry and polarization still enter.
    cell_factor_per_m = 55.0
    r_contact = 35.0 * contact * (1.0 + 2.5 * clay) / np.maximum(saturation + 0.08, 0.08)
    tau_contact = 1.0 / (2.0 * np.pi * (250.0 + 2_000.0 * saturation))

    for index, frequency in enumerate(FREQUENCIES_HZ):
        omega = 2.0 * np.pi * frequency
        dispersion = polarization_strength / (1.0 + np.power(frequency / relaxation_hz, 0.72))
        eps_real = eps_crim + dispersion
        conductance = bulk_ec / cell_factor_per_m
        capacitance = EPSILON_0 * eps_real / cell_factor_per_m
        z_bulk = 1.0 / (conductance + 1j * omega * capacitance)
        z_contact = r_contact / np.power(1.0 + 1j * omega * tau_contact, 0.78)
        z_total = z_bulk + z_contact

        log_mag = np.log10(np.abs(z_total))
        phase_deg = np.angle(z_total, deg=True)
        if add_noise:
            # Repeat-reading noise only; project-to-project model error is much
            # larger and is represented by the varied latent parameters above.
            log_mag += rng.normal(0.0, 0.006, len(out))  # about 1.4% magnitude
            phase_deg += rng.normal(0.0, 0.35, len(out))
        out[f"logz_{int(frequency)}hz"] = log_mag
        out[f"phase_{int(frequency)}hz_deg"] = phase_deg

    # Independent thermal channel.  Unknown solid heat capacity, contact, spacing,
    # and finite-volume inversion are represented as multiplicative field error.
    c_s = out["solid_heat_capacity_jkgk"].to_numpy(float)
    heat_capacity = rho_d * c_s + theta * RHO_WATER * WATER_HEAT_CAPACITY
    thermal_factor = out["thermal_contact_factor"].to_numpy(float)
    measured_heat_capacity = heat_capacity * thermal_factor
    if add_noise:
        measured_heat_capacity *= 1.0 + rng.normal(0.0, 0.025, len(out))
    out["volumetric_heat_capacity_jm3k"] = measured_heat_capacity

    # Independent mechanical channel.  It is intentionally sensitive to density,
    # moisture side of optimum, soil family, contact, and support-layer coupling.
    rc = out["relative_compaction"].to_numpy(float)
    omc = out["omc"].to_numpy(float)
    modulus_scale = out["modulus_scale_mpa"].to_numpy(float)
    wet_penalty = np.exp(-12.0 * np.maximum(water - omc, 0.0))
    dry_suction = 1.0 + 1.8 * np.maximum(omc - water, 0.0)
    support = out["support_factor"].to_numpy(float)
    modulus = modulus_scale * np.exp(6.0 * (rc - 0.95)) * wet_penalty * dry_suction * support
    damping = 0.025 + 0.16 * saturation + 0.07 * clay + 0.02 / np.maximum(support, 0.4)
    if add_noise:
        modulus *= 1.0 + rng.normal(0.0, 0.035, len(out))
        damping += rng.normal(0.0, 0.004, len(out))
    out["impact_modulus_mpa"] = modulus
    out["impact_damping_ratio"] = damping
    out["impact_resonance_hz"] = 145.0 * np.sqrt(np.maximum(modulus, 1.0) / 50.0)
    return out


def generate_synthetic_states(n_per_family: int = 600, seed: int = 20260831) -> pd.DataFrame:
    """Generate a broad, physically screened state space for five soil families."""
    rng = np.random.default_rng(seed)
    blocks: list[pd.DataFrame] = []
    for family in SOIL_FAMILIES:
        accepted: list[dict[str, float | str]] = []
        while len(accepted) < n_per_family:
            rc = rng.uniform(0.82, 1.025)
            water = rng.uniform(max(0.015, family.omc - 0.075), family.omc + 0.065)
            rho_d = rc * family.rho_d_max
            porosity = 1.0 - rho_d / family.rho_s
            theta = water * rho_d / RHO_WATER
            if theta / porosity >= 0.97:
                continue
            accepted.append(
                {
                    "soil_family": family.name,
                    "rho_d_kgm3": rho_d,
                    "rho_d_max_kgm3": family.rho_d_max,
                    "water_mass_fraction": water,
                    "temperature_c": rng.uniform(5.0, 42.0),
                    "pore_water_ec_sm": 10 ** rng.uniform(np.log10(0.02), np.log10(2.0)),
                    "rho_s_kgm3": family.rho_s,
                    "eps_s": family.eps_s * rng.normal(1.0, 0.035),
                    "clay_fraction": np.clip(family.clay_fraction + rng.normal(0.0, 0.018), 0.0, 0.70),
                    "surface_conductivity_sm": family.surface_conductivity * 10 ** rng.normal(0.0, 0.16),
                    "solid_heat_capacity_jkgk": family.solid_heat_capacity * rng.normal(1.0, 0.035),
                    "modulus_scale_mpa": family.modulus_scale_mpa * rng.normal(1.0, 0.10),
                    "omc": family.omc,
                    "contact_factor": 10 ** rng.normal(0.0, 0.10),
                    "thermal_contact_factor": rng.normal(1.0, 0.045),
                    "support_factor": np.clip(rng.normal(1.0, 0.12), 0.65, 1.35),
                }
            )
        blocks.append(pd.DataFrame(accepted))
    raw = pd.concat(blocks, ignore_index=True)
    return forward_observables(raw, add_noise=True, seed=seed + 1)


def em_feature_names() -> list[str]:
    names: list[str] = []
    for frequency in FREQUENCIES_HZ:
        names.extend([f"logz_{int(frequency)}hz", f"phase_{int(frequency)}hz_deg"])
    return names


def feature_sets() -> dict[str, list[str]]:
    em = em_feature_names()
    return {
        "EM only": em,
        "EM + temperature": em + ["temperature_c"],
        "EM + thermal": em + ["temperature_c", "volumetric_heat_capacity_jm3k"],
        "EM + impact": em + ["temperature_c", "impact_modulus_mpa", "impact_damping_ratio", "impact_resonance_hz"],
        "EM + thermal + impact": em
        + [
            "temperature_c",
            "volumetric_heat_capacity_jm3k",
            "impact_modulus_mpa",
            "impact_damping_ratio",
            "impact_resonance_hz",
        ],
    }


def deterministic_reference(family: SoilFamily, **overrides: float) -> pd.DataFrame:
    row: dict[str, float | str] = {
        "soil_family": family.name,
        "rho_d_kgm3": 0.95 * family.rho_d_max,
        "rho_d_max_kgm3": family.rho_d_max,
        "water_mass_fraction": family.omc,
        "temperature_c": 25.0,
        "pore_water_ec_sm": 0.25,
        "rho_s_kgm3": family.rho_s,
        "eps_s": family.eps_s,
        "clay_fraction": family.clay_fraction,
        "surface_conductivity_sm": family.surface_conductivity,
        "solid_heat_capacity_jkgk": family.solid_heat_capacity,
        "modulus_scale_mpa": family.modulus_scale_mpa,
        "omc": family.omc,
        "contact_factor": 1.0,
        "thermal_contact_factor": 1.0,
        "support_factor": 1.0,
    }
    row.update(overrides)
    return forward_observables(pd.DataFrame([row]), add_noise=False)


def rows_to_csv(rows: Iterable[dict[str, object]], path: str) -> None:
    pd.DataFrame(list(rows)).to_csv(path, index=False)
