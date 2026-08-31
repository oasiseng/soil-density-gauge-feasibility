"""Focused invariants for the feasibility-analysis code."""

from __future__ import annotations

import unittest

from acceptance_risk import pass_probability
from soil_models import SOIL_FAMILIES, deterministic_reference, generate_synthetic_states
from uncertainty_budget import direct_density_budget, thermal_density_budget


class AnalysisTests(unittest.TestCase):
    def test_phase_state_is_physical(self) -> None:
        frame = generate_synthetic_states(20, seed=7)
        self.assertTrue(((frame["porosity"] > 0) & (frame["porosity"] < 1)).all())
        self.assertTrue(((frame["degree_saturation"] >= 0) & (frame["degree_saturation"] < 1)).all())
        self.assertTrue((frame["wet_density_kgm3"] > frame["rho_d_kgm3"]).all())

    def test_compaction_increases_solid_fraction(self) -> None:
        family = SOIL_FAMILIES[0]
        low = deterministic_reference(family, rho_d_kgm3=0.90 * family.rho_d_max)
        high = deterministic_reference(family, rho_d_kgm3=0.98 * family.rho_d_max)
        self.assertLess(float(high.iloc[0]["porosity"]), float(low.iloc[0]["porosity"]))

    def test_pass_probability_is_monotonic(self) -> None:
        self.assertLess(pass_probability(94.0, 95.0, 1.0, 0.0), pass_probability(96.0, 95.0, 1.0, 0.0))

    def test_combined_uncertainty_exceeds_each_component(self) -> None:
        for budget in (direct_density_budget(), thermal_density_budget()):
            combined = float(budget.loc[budget["contributor"] == "COMBINED RSS", "density_sigma_kgm3"].iloc[0])
            components = budget.loc[budget["contributor"] != "COMBINED RSS", "density_sigma_kgm3"]
            self.assertGreaterEqual(combined, float(components.max()))


if __name__ == "__main__":
    unittest.main()
