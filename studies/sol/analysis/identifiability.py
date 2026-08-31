"""Quantify information limits in synthetic EM and multi-physics soil signals."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from soil_models import (
    FREQUENCIES_HZ,
    SOIL_FAMILIES,
    deterministic_reference,
    em_feature_names,
    feature_sets,
    generate_synthetic_states,
)


PCF_PER_KGM3 = 0.0624279606


def _standardize(train: np.ndarray, test: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    mean = train.mean(axis=0)
    scale = train.std(axis=0)
    scale[scale < 1e-12] = 1.0
    return (train - mean) / scale, (test - mean) / scale


def _quadratic_features(values: np.ndarray) -> np.ndarray:
    # Linear, squared, and limited adjacent cross terms provide a flexible but
    # inspectable surrogate without requiring a machine-learning framework.
    columns = [values, values**2]
    if values.shape[1] > 1:
        columns.append(values[:, :-1] * values[:, 1:])
    return np.concatenate(columns, axis=1)


def _ridge_predict(
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_test: np.ndarray,
    penalty: float = 2.0,
) -> np.ndarray:
    x_train, x_test = _standardize(x_train, x_test)
    x_train = _quadratic_features(x_train)
    x_test = _quadratic_features(x_test)
    y_mean = y_train.mean()
    x_train = np.column_stack([np.ones(len(x_train)), x_train])
    x_test = np.column_stack([np.ones(len(x_test)), x_test])
    regularizer = np.eye(x_train.shape[1]) * penalty
    regularizer[0, 0] = 0.0
    beta = np.linalg.solve(x_train.T @ x_train + regularizer, x_train.T @ (y_train - y_mean))
    return y_mean + x_test @ beta


def _metrics(actual: np.ndarray, predicted: np.ndarray) -> dict[str, float]:
    error = predicted - actual
    mae = float(np.mean(np.abs(error)))
    rmse = float(np.sqrt(np.mean(error**2)))
    bias = float(np.mean(error))
    denominator = float(np.sum((actual - actual.mean()) ** 2))
    r2 = float(1.0 - np.sum(error**2) / denominator) if denominator > 0 else float("nan")
    return {
        "mae_kgm3": mae,
        "rmse_kgm3": rmse,
        "rmse_pcf": rmse * PCF_PER_KGM3,
        "bias_kgm3": bias,
        "r2": r2,
    }


def evaluate_models(frame: pd.DataFrame, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows: list[dict[str, object]] = []
    target = "rho_d_kgm3"

    # Pooled random split: included because it can look impressive while learning
    # between-soil differences rather than within-soil compaction.
    shuffled = rng.permutation(len(frame))
    split = int(0.75 * len(frame))
    pooled_train, pooled_test = shuffled[:split], shuffled[split:]

    for set_name, features in feature_sets().items():
        prediction = _ridge_predict(
            frame.iloc[pooled_train][features].to_numpy(float),
            frame.iloc[pooled_train][target].to_numpy(float),
            frame.iloc[pooled_test][features].to_numpy(float),
        )
        rows.append(
            {
                "validation": "pooled random split",
                "held_out_soil": "none",
                "feature_set": set_name,
                **_metrics(frame.iloc[pooled_test][target].to_numpy(float), prediction),
            }
        )

    # Leave-one-soil-out: the critical universal-calibration challenge.
    for held_out in sorted(frame["soil_family"].unique()):
        train = frame["soil_family"] != held_out
        test = ~train
        for set_name, features in feature_sets().items():
            prediction = _ridge_predict(
                frame.loc[train, features].to_numpy(float),
                frame.loc[train, target].to_numpy(float),
                frame.loc[test, features].to_numpy(float),
            )
            rows.append(
                {
                    "validation": "leave-one-soil-out",
                    "held_out_soil": held_out,
                    "feature_set": set_name,
                    **_metrics(frame.loc[test, target].to_numpy(float), prediction),
                }
            )

    # Project-specific calibration: random split separately within each material.
    for soil_name, soil_frame in frame.groupby("soil_family"):
        order = rng.permutation(len(soil_frame))
        split = int(0.70 * len(soil_frame))
        train_frame = soil_frame.iloc[order[:split]]
        test_frame = soil_frame.iloc[order[split:]]
        for set_name, features in feature_sets().items():
            prediction = _ridge_predict(
                train_frame[features].to_numpy(float),
                train_frame[target].to_numpy(float),
                test_frame[features].to_numpy(float),
            )
            rows.append(
                {
                    "validation": "project-specific split",
                    "held_out_soil": soil_name,
                    "feature_set": set_name,
                    **_metrics(test_frame[target].to_numpy(float), prediction),
                }
            )
    return pd.DataFrame(rows)


def find_degenerate_pairs(frame: pd.DataFrame, seed: int, sample_size: int = 1_100) -> pd.DataFrame:
    """Find cross-soil states that are close in EM space but far in density."""
    rng = np.random.default_rng(seed)
    sample = frame.iloc[rng.choice(len(frame), min(sample_size, len(frame)), replace=False)].reset_index(drop=True)
    features = em_feature_names()
    values = sample[features].to_numpy(float)

    # Scale by an optimistic single-reading noise floor: about 1.4% impedance
    # magnitude and 0.35 degree phase.  Distance near one means roughly one RMS
    # noise unit per channel.
    noise = np.asarray([0.006, 0.35] * len(FREQUENCIES_HZ))
    normalized = values / noise
    best: list[dict[str, object]] = []
    for i in range(len(sample)):
        density_gap = np.abs(sample["rho_d_kgm3"].to_numpy() - sample.loc[i, "rho_d_kgm3"])
        cross_soil = sample["soil_family"].to_numpy() != sample.loc[i, "soil_family"]
        eligible = cross_soil & (density_gap >= 100.0)
        if not np.any(eligible):
            continue
        candidates = np.where(eligible)[0]
        rms_distance = np.sqrt(np.mean((normalized[candidates] - normalized[i]) ** 2, axis=1))
        j = candidates[int(np.argmin(rms_distance))]
        best.append(
            {
                "em_rms_noise_units": float(rms_distance.min()),
                "soil_a": sample.loc[i, "soil_family"],
                "soil_b": sample.loc[j, "soil_family"],
                "rho_d_a_kgm3": sample.loc[i, "rho_d_kgm3"],
                "rho_d_b_kgm3": sample.loc[j, "rho_d_kgm3"],
                "density_gap_kgm3": density_gap[j],
                "density_gap_pcf": density_gap[j] * PCF_PER_KGM3,
                "water_a_percent": 100 * sample.loc[i, "water_mass_fraction"],
                "water_b_percent": 100 * sample.loc[j, "water_mass_fraction"],
                "temperature_a_c": sample.loc[i, "temperature_c"],
                "temperature_b_c": sample.loc[j, "temperature_c"],
                "pore_ec_a_sm": sample.loc[i, "pore_water_ec_sm"],
                "pore_ec_b_sm": sample.loc[j, "pore_water_ec_sm"],
            }
        )
    return pd.DataFrame(best).sort_values("em_rms_noise_units").drop_duplicates(
        subset=["soil_a", "soil_b", "rho_d_a_kgm3", "rho_d_b_kgm3"]
    ).head(20)


def jacobian_sensitivity() -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    features = em_feature_names()
    noise = np.asarray([0.006, 0.35] * len(FREQUENCIES_HZ))
    perturbations = {
        "density +10 kg/m3": ("rho_d_kgm3", 10.0),
        "water +0.5 percentage point": ("water_mass_fraction", 0.005),
        "pore EC +10%": ("pore_water_ec_sm", 0.025),
        "temperature +1 C": ("temperature_c", 1.0),
        "contact factor +5%": ("contact_factor", 0.05),
    }
    for family in SOIL_FAMILIES:
        base = deterministic_reference(family)
        base_vector = base[features].to_numpy(float)[0]
        response_vectors: dict[str, np.ndarray] = {}
        for label, (field, delta) in perturbations.items():
            original = float(base.iloc[0][field])
            changed = deterministic_reference(family, **{field: original + delta})
            response_vectors[label] = (changed[features].to_numpy(float)[0] - base_vector) / noise

        density_vector = response_vectors["density +10 kg/m3"]
        matrix = np.column_stack(list(response_vectors.values()))
        singular_values = np.linalg.svd(matrix, compute_uv=False)
        condition = float(singular_values.max() / max(singular_values.min(), 1e-12))
        for label, vector in response_vectors.items():
            denominator = np.linalg.norm(density_vector) * np.linalg.norm(vector)
            cosine = float(np.dot(density_vector, vector) / denominator) if denominator else float("nan")
            rows.append(
                {
                    "soil_family": family.name,
                    "perturbation": label,
                    "response_rms_noise_units": float(np.sqrt(np.mean(vector**2))),
                    "cosine_with_density_direction": cosine,
                    "five_parameter_jacobian_condition_number": condition,
                }
            )
    return pd.DataFrame(rows)


def write_summary(metrics: pd.DataFrame, pairs: pd.DataFrame, sensitivity: pd.DataFrame, path: Path) -> None:
    pooled = metrics[metrics["validation"] == "pooled random split"].sort_values("rmse_kgm3")
    lofo = (
        metrics[metrics["validation"] == "leave-one-soil-out"]
        .groupby("feature_set", as_index=False)[["mae_kgm3", "rmse_kgm3", "rmse_pcf", "r2"]]
        .mean()
        .sort_values("rmse_kgm3")
    )
    project = (
        metrics[metrics["validation"] == "project-specific split"]
        .groupby("feature_set", as_index=False)[["mae_kgm3", "rmse_kgm3", "rmse_pcf", "r2"]]
        .mean()
        .sort_values("rmse_kgm3")
    )
    sensitivity_summary = (
        sensitivity.groupby("perturbation", as_index=False)
        .agg(
            mean_response_rms_noise_units=("response_rms_noise_units", "mean"),
            mean_cosine_with_density=("cosine_with_density_direction", "mean"),
            maximum_cosine_with_density=("cosine_with_density_direction", "max"),
        )
        .sort_values("mean_response_rms_noise_units", ascending=False)
    )
    median_condition = float(
        sensitivity.groupby("soil_family")["five_parameter_jacobian_condition_number"].first().median()
    )
    lines = [
        "# Synthetic identifiability results",
        "",
        "> **ASSUMPTION / LIMITATION:** These are outcomes of an explicitly synthetic forward model. They identify likely failure modes and experiments; they do not validate an instrument or establish field accuracy.",
        "",
        "## Pooled random split",
        "",
        pooled.to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Leave-one-soil-out mean",
        "",
        lofo.to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Project-specific calibration mean",
        "",
        project.to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Closest materially different EM pair",
        "",
        pairs.head(5).to_markdown(index=False, floatfmt=".3f"),
        "",
        "## Local EM sensitivity attack",
        "",
        sensitivity_summary.to_markdown(index=False, floatfmt=".3f"),
        "",
        f"The median five-parameter normalized Jacobian condition number is {median_condition:,.0f}. In this stress-test model, water, pore EC, and temperature perturbations move the EM vector in almost the same local direction as density. The magnitude and condition number are model-dependent; the near-collinearity is the experimental target.",
        "",
        "## Interpretation",
        "",
        "- A pooled random split can reward a model for identifying soil family rather than resolving density changes within a material.",
        "- Leave-one-soil-out error is the relevant attack on a universal calibration.",
        "- Project-specific calibration asks the narrower, ASTM-like question: can the sensor track states of a known material after physical references exist?",
        "- Thermal and impact channels add independent equations, but their nuisance variables (solid heat capacity, probe spacing/contact, suction, support layer, stress state) remain calibration variables.",
        "- A close pair is not proof that real instruments are indistinguishable. It is a concrete recipe for adversarial physical specimens that the V0 experiment must include.",
        "",
        "Full results: `identifiability_metrics.csv`, `degenerate_pairs.csv`, and `sensitivity_jacobian.csv`.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "outputs")
    parser.add_argument("--seed", type=int, default=20260831)
    parser.add_argument("--states-per-family", type=int, default=600)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    frame = generate_synthetic_states(args.states_per_family, args.seed)
    metrics = evaluate_models(frame, args.seed + 10)
    pairs = find_degenerate_pairs(frame, args.seed + 20)
    sensitivity = jacobian_sensitivity()

    metrics.to_csv(args.output / "identifiability_metrics.csv", index=False)
    pairs.to_csv(args.output / "degenerate_pairs.csv", index=False)
    sensitivity.to_csv(args.output / "sensitivity_jacobian.csv", index=False)
    frame.sample(min(250, len(frame)), random_state=args.seed).to_csv(args.output / "synthetic_state_sample.csv", index=False)
    write_summary(metrics, pairs, sensitivity, args.output / "identifiability_summary.md")
    manifest = {
        "seed": args.seed,
        "states_per_family": args.states_per_family,
        "soil_families": [family.name for family in SOIL_FAMILIES],
        "frequencies_hz": FREQUENCIES_HZ.tolist(),
    }
    (args.output / "simulation_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote identifiability results to {args.output}")


if __name__ == "__main__":
    main()
