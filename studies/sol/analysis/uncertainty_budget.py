"""First-order uncertainty budgets for direct and thermal density routes."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import pandas as pd


PCF_PER_KGM3 = 0.0624279606
RHO_WATER = 998.2
C_WATER = 4180.0


def direct_density_budget() -> pd.DataFrame:
    # Reference state: 1.80 kg wet excavated soil, 1.00 L hole, w=10%.
    wet_mass_g = 1_800.0
    volume_cm3 = 1_000.0
    water = 0.10
    dry_density = (wet_mass_g / 1_000.0) / (volume_cm3 / 1_000_000.0) / (1.0 + water)
    contributors = [
        ("wet mass", 2.0 / wet_mass_g),
        ("hole volume", 15.0 / volume_cm3),
        ("gravimetric water", 0.004 / (1.0 + water)),
    ]
    rows = []
    total_variance = sum(relative**2 for _, relative in contributors)
    for name, relative in contributors:
        sigma = dry_density * relative
        rows.append(
            {
                "route": "direct mass-volume-moisture",
                "contributor": name,
                "one_sigma_relative_percent": 100.0 * relative,
                "density_sigma_kgm3": sigma,
                "density_sigma_pcf": sigma * PCF_PER_KGM3,
                "variance_share_percent": 100.0 * relative**2 / total_variance,
            }
        )
    combined = dry_density * math.sqrt(total_variance)
    rows.append(
        {
            "route": "direct mass-volume-moisture",
            "contributor": "COMBINED RSS",
            "one_sigma_relative_percent": 100.0 * math.sqrt(total_variance),
            "density_sigma_kgm3": combined,
            "density_sigma_pcf": combined * PCF_PER_KGM3,
            "variance_share_percent": 100.0,
        }
    )
    return pd.DataFrame(rows)


def thermal_density_budget() -> pd.DataFrame:
    # rho_d = (C - theta*rho_w*c_w) / c_s
    rho_d = 1_800.0
    theta = 0.18
    c_s = 800.0
    heat_capacity = rho_d * c_s + theta * RHO_WATER * C_WATER
    inputs = [
        ("volumetric heat capacity C", 0.02 * heat_capacity, 1.0 / c_s),
        ("volumetric water theta", 0.010, -RHO_WATER * C_WATER / c_s),
        ("solid heat capacity c_s", 0.04 * c_s, -rho_d / c_s),
    ]
    rows = []
    variances = [(name, (sigma_input * sensitivity) ** 2, sigma_input, sensitivity) for name, sigma_input, sensitivity in inputs]
    total_variance = sum(value for _, value, _, _ in variances)
    for name, variance, sigma_input, sensitivity in variances:
        sigma = math.sqrt(variance)
        rows.append(
            {
                "route": "thermal heat-capacity inversion",
                "contributor": name,
                "input_one_sigma": sigma_input,
                "sensitivity_kgm3_per_input_unit": sensitivity,
                "density_sigma_kgm3": sigma,
                "density_sigma_pcf": sigma * PCF_PER_KGM3,
                "variance_share_percent": 100.0 * variance / total_variance,
            }
        )
    combined = math.sqrt(total_variance)
    rows.append(
        {
            "route": "thermal heat-capacity inversion",
            "contributor": "COMBINED RSS",
            "input_one_sigma": float("nan"),
            "sensitivity_kgm3_per_input_unit": float("nan"),
            "density_sigma_kgm3": combined,
            "density_sigma_pcf": combined * PCF_PER_KGM3,
            "variance_share_percent": 100.0,
        }
    )
    return pd.DataFrame(rows)


def thermal_requirements() -> pd.DataFrame:
    # Allocate equal variance to C, theta, and c_s for a combined 1.0 pcf target.
    rho_d = 1_800.0
    theta = 0.18
    c_s = 800.0
    heat_capacity = rho_d * c_s + theta * RHO_WATER * C_WATER
    target_kgm3 = 1.0 / PCF_PER_KGM3
    allocation = target_kgm3 / math.sqrt(3.0)
    return pd.DataFrame(
        [
            {
                "input": "volumetric heat capacity C",
                "maximum_one_sigma": allocation * c_s,
                "required_relative_percent": 100.0 * allocation * c_s / heat_capacity,
            },
            {
                "input": "volumetric water theta",
                "maximum_one_sigma": allocation * c_s / (RHO_WATER * C_WATER),
                "required_relative_percent": 100.0 * allocation * c_s / (RHO_WATER * C_WATER) / theta,
            },
            {
                "input": "solid heat capacity c_s",
                "maximum_one_sigma": allocation * c_s / rho_d,
                "required_relative_percent": 100.0 * allocation / rho_d,
            },
        ]
    )


def write_summary(direct: pd.DataFrame, thermal: pd.DataFrame, requirements: pd.DataFrame, path: Path) -> None:
    lines = [
        "# Density uncertainty budgets",
        "",
        "> **ASSUMPTION:** First-order, independent, one-sigma uncertainties at one representative state. Correlated bias and sampling mismatch are omitted, so these budgets are optimistic.",
        "",
        "## Direct mass-volume-moisture route",
        "",
        direct.to_markdown(index=False, floatfmt=".3f"),
        "",
        "The direct route measures the defining quantities. Its dominant low-cost problem is normally hole volume, not scale resolution.",
        "",
        "## Thermal heat-capacity inversion",
        "",
        thermal.to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Thermal input precision needed for a combined 1.0 pcf target",
        "",
        requirements.to_markdown(index=False, floatfmt=".4f"),
        "",
        "Thermal sensing adds genuinely independent mass-sensitive information, but the inverse calculation amplifies errors in volumetric water and mineral heat capacity. It is therefore a valuable V0 experiment and a weak basis for promising a universal field gauge.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "outputs")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    direct = direct_density_budget()
    thermal = thermal_density_budget()
    requirements = thermal_requirements()
    direct.to_csv(args.output / "direct_density_uncertainty.csv", index=False)
    thermal.to_csv(args.output / "thermal_density_uncertainty.csv", index=False)
    requirements.to_csv(args.output / "thermal_precision_requirements.csv", index=False)
    write_summary(direct, thermal, requirements, args.output / "uncertainty_budget_summary.md")
    print(f"Wrote uncertainty budgets to {args.output}")


if __name__ == "__main__":
    main()
