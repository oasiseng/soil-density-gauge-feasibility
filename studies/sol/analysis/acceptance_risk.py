"""Evaluate false-pass/false-fail risk near a 95% Proctor threshold."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd


def normal_cdf(value: float) -> float:
    return 0.5 * (1.0 + math.erf(value / math.sqrt(2.0)))


def combined_rc_sigma_percent(
    density_sigma_pcf: float,
    mdd_pcf: float,
    proctor_sigma_percent: float,
    readings: int,
    irreducible_density_sigma_pcf: float,
) -> float:
    repeatable = density_sigma_pcf / math.sqrt(readings)
    density_component = 100.0 * math.sqrt(repeatable**2 + irreducible_density_sigma_pcf**2) / mdd_pcf
    return math.sqrt(density_component**2 + proctor_sigma_percent**2)


def pass_probability(true_rc_percent: float, threshold_percent: float, sigma_percent: float, bias_percent: float) -> float:
    z = (threshold_percent - true_rc_percent - bias_percent) / sigma_percent
    return 1.0 - normal_cdf(z)


def scenario_table() -> pd.DataFrame:
    scenarios = [
        ("aspirational laboratory", 0.7, 0.3),
        ("tight field target", 1.5, 0.7),
        ("credible low-cost target", 2.5, 1.2),
        ("photogrammetry-like spread", 4.0, 2.0),
        ("thermal literature scale", 7.0, 3.0),
    ]
    rows: list[dict[str, float | str | int]] = []
    mdd = 120.0
    for name, repeat_sigma, irreducible_sigma in scenarios:
        for readings in (1, 3, 9):
            sigma_rc = combined_rc_sigma_percent(repeat_sigma, mdd, 0.5, readings, irreducible_sigma)
            # Guard band that limits P(pass | true 94%) to 5%.
            guard = 94.0 + 1.6448536269514722 * sigma_rc - 95.0
            guard = max(0.0, guard)
            threshold = 95.0 + guard
            rows.append(
                {
                    "scenario": name,
                    "readings": readings,
                    "repeatable_sigma_pcf": repeat_sigma,
                    "irreducible_sigma_pcf": irreducible_sigma,
                    "proctor_sigma_percent_rc": 0.5,
                    "combined_sigma_percent_rc": sigma_rc,
                    "false_pass_at_true_94_percent": pass_probability(94.0, 95.0, sigma_rc, 0.0),
                    "false_fail_at_true_96_percent": 1.0 - pass_probability(96.0, 95.0, sigma_rc, 0.0),
                    "guard_band_percent_for_5pct_false_pass_at_94": guard,
                    "false_fail_at_true_96_with_guard": 1.0 - pass_probability(96.0, threshold, sigma_rc, 0.0),
                }
            )
    return pd.DataFrame(rows)


def decision_zones() -> pd.DataFrame:
    rows: list[dict[str, float | str]] = []
    # A three-way rule: PASS only if the lower 95% bound exceeds 95%; FAIL only
    # if the upper bound is below 95%; everything else requires reference testing.
    for sigma_rc in (0.6, 1.0, 1.5, 2.0, 3.0):
        pass_above = 95.0 + 1.96 * sigma_rc
        fail_below = 95.0 - 1.96 * sigma_rc
        rows.append(
            {
                "combined_sigma_percent_rc": sigma_rc,
                "automatic_fail_if_estimate_below_percent": fail_below,
                "automatic_pass_if_estimate_above_percent": pass_above,
                "inconclusive_band_width_percent_rc": pass_above - fail_below,
            }
        )
    return pd.DataFrame(rows)


def required_precision() -> pd.DataFrame:
    rows: list[dict[str, float]] = []
    # With no guard band and zero bias, sigma must satisfy these one-sided risks.
    for true_rc, max_false_pass in ((94.0, 0.05), (93.0, 0.01), (92.0, 0.001)):
        z = {0.05: 1.6448536269514722, 0.01: 2.3263478740408408, 0.001: 3.090232306167813}[max_false_pass]
        max_sigma = (95.0 - true_rc) / z
        rows.append(
            {
                "true_failing_rc_percent": true_rc,
                "maximum_false_pass_probability": max_false_pass,
                "required_combined_sigma_percent_rc": max_sigma,
                "equivalent_sigma_pcf_at_120_pcf_mdd": max_sigma * 1.20,
            }
        )
    return pd.DataFrame(rows)


def write_summary(scenarios: pd.DataFrame, zones: pd.DataFrame, precision: pd.DataFrame, path: Path) -> None:
    one_read = scenarios[scenarios["readings"] == 1]
    lines = [
        "# Statistical acceptance risk",
        "",
        "> **ASSUMPTION:** Gaussian, unbiased errors; 120 pcf Proctor MDD; 0.5 percentage-point Proctor-reference uncertainty. Real field errors may be skewed, heteroscedastic, soil-dependent, and biased, so physical validation must use empirical prediction intervals.",
        "",
        "## Single-reading scenarios",
        "",
        one_read.to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Required combined precision with an unguarded 95% threshold",
        "",
        precision.to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Three-way decision zones",
        "",
        zones.to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Decision implication",
        "",
        "A point estimate followed by a hard PASS at 95.0% is unsafe unless combined instrument, sampling, and Proctor uncertainty is exceptionally small. Replication reduces only repeatable noise; it does not average away wrong soil models, bias, support-layer effects, or Proctor mismatch. A credible early product therefore needs PASS / FAIL / INCONCLUSIVE logic and physical reference testing inside the inconclusive band.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "outputs")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    scenarios = scenario_table()
    zones = decision_zones()
    precision = required_precision()
    scenarios.to_csv(args.output / "acceptance_risk_scenarios.csv", index=False)
    zones.to_csv(args.output / "acceptance_decision_zones.csv", index=False)
    precision.to_csv(args.output / "acceptance_required_precision.csv", index=False)
    write_summary(scenarios, zones, precision, args.output / "acceptance_risk_summary.md")
    print(f"Wrote acceptance-risk results to {args.output}")


if __name__ == "__main__":
    main()
