# Reproducible feasibility analyses

These scripts are attacks on the proposed measurement concept, not product calibration software.

- `identifiability.py` builds five synthetic soil families, calculates CRIM-style dielectric response, bulk and surface conduction, contact impedance, thermal heat capacity, and mechanical response, then compares pooled, leave-one-soil-out, and project-specific predictions.
- `acceptance_risk.py` calculates false-pass and false-fail consequences at a 95% Proctor threshold.
- `uncertainty_budget.py` compares direct mass-volume-moisture and thermal heat-capacity inversions.
- `test_analysis.py` checks phase-state and statistical invariants.
- `run_all.py` regenerates every CSV and Markdown result in `outputs/`.

The forward models are documented assumptions. They are useful for experimental design because they exhibit known physical couplings; they are not evidence that the simulated numerical accuracy will occur in soil.

Run with Python 3.11+:

```powershell
python -m pip install -r requirements.txt
python run_all.py
python -m unittest -v test_analysis.py
```

Random seeds and simulated frequencies are recorded in `outputs/simulation_manifest.json`.
