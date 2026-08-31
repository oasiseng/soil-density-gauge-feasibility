"""
electronics_mc.py — Monte Carlo of instrument-induced dry-density error with PERFECT soil knowledge.

QUESTION
    If the soil model were perfectly calibrated (oracle), how much dry-density error do the
    electronics + electrode contact + geometry alone introduce? This isolates the instrument floor.

ERROR SOURCES (per measurement placement; ASSUMPTIONS documented in ELECTRONICS.md)
    systematic per-frequency residual after open/short/load calibration:
        magnitude 0.3 % (1σ), phase 0.3° (1σ) to 10 MHz, degrading to 1 %/1° at 100 MHz  [baseline]
        alt "cheap" case: 1 % / 1° flat        alt "excellent": 0.1 % / 0.1°
    random per-point noise: 0.1 % / 0.1° (averaged 10 sweeps)
    reference-resistor / gain temperature drift: 50 ppm/°C × ΔT_electronics (0–30 °C) → up to 0.15 %
    parasitic capacitance variation placement-to-placement: ±2 pF (cable flex, hand proximity)
    electrode geometry / cell-constant repeatability: ±0.5 % (rigid array) or ±2 % (hand-driven pins)
    contact: R_c uniform 20–400 Ω per electrode, C_dl log-uniform 5–100 µF (2-electrode only)
    soil temperature knowledge: ±1 °C (IR surface reading vs bulk)

ESTIMATOR
    Nonlinear least squares for [rho_d, w, C_par, log_k_cell (bounded by its repeatability prior),
    R_c, log_C_dl] with the soil parameters fixed at truth. Weighted by the noise model.

OUTPUT: results/electronics_mc.csv — sd and 95 % half-width of dry-density error (pcf) by case.
"""
from __future__ import annotations
import numpy as np, pandas as pd, os
from scipy.optimize import least_squares
from soil_models import (State, Soil, Instrument, pack, forward, noise_sigma, PARAM_NAMES, PCF_PER_GCC,
                         default_frequencies)

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
F = default_frequencies(20, 1e3, 1e8)
N = F.size
rng = np.random.default_rng(11)

CASES = {
    "baseline 0.3%/0.3deg, rigid 4E":   dict(mag=0.003, ph=np.deg2rad(0.3), kcell=0.005, two_e=False),
    "baseline, hand pins 4E (k 2%)":     dict(mag=0.003, ph=np.deg2rad(0.3), kcell=0.02, two_e=False),
    "baseline, rigid 2E":                dict(mag=0.003, ph=np.deg2rad(0.3), kcell=0.005, two_e=True),
    "cheap 1%/1deg, rigid 4E":           dict(mag=0.01, ph=np.deg2rad(1.0), kcell=0.005, two_e=False),
    "excellent 0.1%/0.1deg, rigid 4E":   dict(mag=0.001, ph=np.deg2rad(0.1), kcell=0.005, two_e=False),
    "excellent, hand pins 4E (k 2%)":    dict(mag=0.001, ph=np.deg2rad(0.1), kcell=0.02, two_e=False),
}
SOILS = {
    "SP sand":      (Soil(clay=0.02, ssa_clay=20, sigma_w=0.02, eps_s=4.6), State(1.80, 0.10)),
    "SM silty sand":(Soil(clay=0.08, ssa_clay=60, sigma_w=0.05, eps_s=4.8), State(1.90, 0.11)),
    "CL lean clay": (Soil(clay=0.30, ssa_clay=120, sigma_w=0.10, eps_s=5.0), State(1.75, 0.15)),
}
FIT = ["rho_d", "w", "C_par_pF", "log_k_cell", "R_c", "log_C_dl"]
FIT_IDX = [PARAM_NAMES.index(n) for n in FIT]


def simulate(case, so, st, n_mc=60):  # 150 used for the results in results/electronics_mc.csv (~9 min); 60 for quick reruns
    two_e = case["two_e"]
    errs = []
    for _ in range(n_mc):
        ins = Instrument(two_electrode=two_e,
                         k_cell=0.6 * (1 + case["kcell"] * rng.standard_normal()),
                         C_par=10e-12 + 2e-12 * rng.standard_normal(),
                         R_c=rng.uniform(20, 400), C_dl=10 ** rng.uniform(np.log10(5e-6), np.log10(1e-4)))
        st_true = State(st.rho_d, st.w, st.T)
        p_true = pack(st_true, so, ins)
        y_true = forward(p_true, F, two_e)
        # systematic per-frequency residual (fixed for this sweep) + random noise + drift
        degrade = 1 + 2.3 * np.clip((F - 1e7) / 4e7, 0, 1)
        sys_mag = case["mag"] * degrade * rng.standard_normal(N)
        sys_ph = case["ph"] * degrade * rng.standard_normal(N)
        rnd = np.concatenate([0.001 * rng.standard_normal(N), np.deg2rad(0.1) * rng.standard_normal(N)])
        drift = 50e-6 * rng.uniform(0, 30)
        y_meas = y_true + np.concatenate([sys_mag + drift, sys_ph]) + rnd
        # estimator: soil params known; T known to ±1 C (use a wrong T)
        p_fit0 = p_true.copy()
        p_fit0[PARAM_NAMES.index("T")] = st.T + rng.normal(0, 1.0)
        p_fit0[FIT_IDX] = [1.8, 0.12, 10.0, np.log(0.6), 100.0, np.log(3e-5)]
        sig = noise_sigma(F, mag_rel=max(case["mag"], 0.001), phase_rad=max(case["ph"], np.deg2rad(0.1)))

        def resid(x):
            p = p_fit0.copy(); p[FIT_IDX] = x
            r = (forward(p, F, two_e) - y_meas) / sig
            # prior on k_cell repeatability
            return np.concatenate([r, [(x[3] - np.log(0.6)) / case["kcell"]]])

        lb = [1.2, 0.01, 0.0, np.log(0.4), 0.0, np.log(1e-6)]
        ub = [2.4, 0.40, 40.0, np.log(0.9), 2000.0, np.log(1e-3)]
        r = least_squares(resid, p_fit0[FIT_IDX], bounds=(lb, ub), x_scale="jac", max_nfev=400)
        errs.append((r.x[0] - st.rho_d) * PCF_PER_GCC)
    e = np.array(errs)
    return dict(sd_pcf=e.std(), bias_pcf=e.mean(), p95_halfwidth_pcf=np.percentile(np.abs(e - e.mean()), 95))


if __name__ == "__main__":
    rows = []
    for cname, case in CASES.items():
        for sname, (so, st) in SOILS.items():
            r = simulate(case, so, st)
            r.update(case=cname, soil=sname)
            rows.append(r)
            print(f"{cname:36s} {sname:14s} sd={r['sd_pcf']:.2f} pcf  bias={r['bias_pcf']:+.2f}  95%={r['p95_halfwidth_pcf']:.2f}")
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "electronics_mc.csv"), index=False)
