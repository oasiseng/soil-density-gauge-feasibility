"""
calibration_transfer.py — Simulate the Purdue-style (ASTM D6780-type) empirical two-observable
calibration and quantify how dry-density error grows when field conditions drift from the
laboratory calibration.

WHY THIS MATTERS
    The Fisher-information analysis (identifiability.py) treats the problem as a physics inversion
    with residual uncertainty on soil parameters. Real products (Purdue TDR / MDI, Humboldt EDG/EDGe,
    TransTech SDG) instead fit EMPIRICAL soil-specific constants and then apply them in the field.
    The empirical approach absorbs all soil parameters into a few constants, so it can be far more
    precise than a physics inversion — PROVIDED the field soil is the same as the calibration soil.
    This script quantifies that "provided".

MODEL
    Observables from soil_models forward model: permittivity eps' at 50 MHz (a proxy for TDR
    apparent permittivity Ka) and DC bulk conductivity sigma_b (proxy for ECb).
    Purdue calibration forms (FACT, Siddiqui & Drnevich 1995; Yu & Drnevich 2004):
        sqrt(Ka)  * rho_w/rho_d = a + b*w
        sqrt(ECb) * rho_w/rho_d = c + d*w
    Solve for rho_d and w:
        rho_d = rho_w (d sqrt(Ka) - b sqrt(ECb)) / (a d - b c)
        w     = (c sqrt(Ka) - a sqrt(ECb)) / (b sqrt(ECb) - d sqrt(Ka))

EXPERIMENT
    1. "Lab" calibration: N_cal mold points spanning w = w_opt-4 .. w_opt+4 %, rho_d from the
       Proctor curve, with measurement noise. Fit a,b,c,d by least squares.
    2. "Field" application on M points with the SAME soil (baseline), then with drifts:
         pore-water EC x0.7 / x1.5 / x2 (rain dilution / evaporation / different water source),
         temperature +10 °C / -10 °C (with and without a 2 %/°C correction),
         clay fraction ±0.03 (borrow-pit variability),
         solid permittivity ±0.2, alpha ±0.03.
    3. Report bias, SD and RMSE of dry density error (pcf) and water content error (points).

OUTPUT: results/calibration_transfer.csv
"""
from __future__ import annotations
import numpy as np, pandas as pd, os
from dataclasses import replace
from soil_models import State, Soil, complex_permittivity, PCF_PER_GCC

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)


def observe(st: State, so: Soil, noise=True, eps_rel=0.01, sig_rel=0.01):
    """Return (Ka, ECb) proxies with measurement noise (1 % each, ASSUMPTION consistent with a good
    front end after calibration; TDR Ka precision is typically ~1–2 %)."""
    f = np.array([5e7])
    eps_r, sig_eff, sig_dc = complex_permittivity(f, st, so)
    Ka, ECb = eps_r[0], sig_dc
    if noise:
        Ka *= 1 + eps_rel * rng.standard_normal()
        ECb *= 1 + sig_rel * rng.standard_normal()
    return Ka, max(ECb, 1e-5)


def proctor_curve(w, w_opt, rho_max, k=60.0):
    """Toy Proctor parabola in (w, rho_d): rho_d = rho_max - k*(w-w_opt)^2 (g/cm³). ASSUMPTION."""
    return rho_max - k * (w - w_opt) ** 2


def fit_constants(points):
    Ka = np.array([p[0] for p in points]); ECb = np.array([p[1] for p in points])
    rho = np.array([p[2] for p in points]); w = np.array([p[3] for p in points])
    A = np.vstack([np.ones_like(w), w]).T
    a, b = np.linalg.lstsq(A, np.sqrt(Ka) / rho, rcond=None)[0]
    c, d = np.linalg.lstsq(A, np.sqrt(ECb) / rho, rcond=None)[0]
    return a, b, c, d


def invert(Ka, ECb, a, b, c, d):
    sk, se = np.sqrt(Ka), np.sqrt(ECb)
    rho_d = (d * sk - b * se) / (a * d - b * c)
    w = (c * sk - a * se) / (b * se - d * sk)
    return rho_d, w


def run(so_base: Soil, w_opt=0.12, rho_max=1.85, T_lab=20.0, n_cal=5, n_field=200, label=""):
    # ---- lab calibration ----
    cal = []
    for w in np.linspace(w_opt - 0.04, w_opt + 0.04, n_cal):
        rho = proctor_curve(w, w_opt, rho_max)
        Ka, ECb = observe(State(rho, w, T_lab), so_base)
        cal.append((Ka, ECb, rho, w))
    a, b, c, d = fit_constants(cal)

    scenarios = {
        "baseline (same soil, same water, same T)": dict(),
        "pore EC x0.7 (rain dilution)": dict(sigma_w=so_base.sigma_w * 0.7),
        "pore EC x1.5": dict(sigma_w=so_base.sigma_w * 1.5),
        "pore EC x2.0 (different water source)": dict(sigma_w=so_base.sigma_w * 2.0),
        "T +10 C, no correction": dict(T=T_lab + 10),
        "T +10 C, 2%/C EC correction": dict(T=T_lab + 10, Tcorr=True),
        "T -10 C, no correction": dict(T=T_lab - 10),
        "clay +0.03": dict(clay=so_base.clay + 0.03),
        "clay -0.03": dict(clay=max(0.0, so_base.clay - 0.03)),
        "eps_s +0.2 (mineralogy)": dict(eps_s=so_base.eps_s + 0.2),
        "alpha +0.03 (structure)": dict(alpha=so_base.alpha + 0.03),
    }
    rows = []
    for name, ch in scenarios.items():
        T = ch.pop("T", T_lab); Tcorr = ch.pop("Tcorr", False)
        so = replace(so_base, **ch)
        errs_r, errs_w = [], []
        for _ in range(n_field):
            w_true = rng.uniform(w_opt - 0.03, w_opt + 0.03)
            rho_true = proctor_curve(w_true, w_opt, rho_max) * rng.uniform(0.92, 1.0)  # 92–100 % of curve
            Ka, ECb = observe(State(rho_true, w_true, T), so)
            if Tcorr:
                ECb = ECb / (1 + 0.02 * (T - 25.0)) * (1 + 0.02 * (T_lab - 25.0))
            rho_hat, w_hat = invert(Ka, ECb, a, b, c, d)
            errs_r.append((rho_hat - rho_true) * PCF_PER_GCC)
            errs_w.append((w_hat - w_true) * 100)
        er, ew = np.array(errs_r), np.array(errs_w)
        rows.append(dict(soil=label, scenario=name, bias_pcf=er.mean(), sd_pcf=er.std(), rmse_pcf=np.sqrt((er**2).mean()),
                         bias_w_pts=ew.mean(), sd_w_pts=ew.std(), a=a, b=b, c=c, d=d, cond=abs(a * d - b * c)))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    pd.set_option("display.width", 220, "display.max_rows", 200)
    soils = {
        "SP sand":   (Soil(clay=0.02, ssa_clay=20, sigma_w=0.02, eps_s=4.6), 0.10, 1.80),
        "SM silty sand": (Soil(clay=0.08, ssa_clay=60, sigma_w=0.05, eps_s=4.8), 0.11, 1.90),
        "CL lean clay":  (Soil(clay=0.30, ssa_clay=120, sigma_w=0.10, eps_s=5.0), 0.15, 1.75),
        "CH fat clay":   (Soil(clay=0.50, ssa_clay=500, sigma_w=0.20, eps_s=5.2), 0.22, 1.55),
    }
    dfs = [run(so, w_opt, rmax, label=name) for name, (so, w_opt, rmax) in soils.items()]
    df = pd.concat(dfs, ignore_index=True)
    df.to_csv(os.path.join(OUT, "calibration_transfer.csv"), index=False)
    print(df[["soil", "scenario", "bias_pcf", "sd_pcf", "rmse_pcf", "bias_w_pts", "sd_w_pts"]].round(2).to_string(index=False))
    print("\nFitted constants (a,b,c,d) and conditioning |ad-bc| per soil:")
    print(df.groupby("soil")[["a", "b", "c", "d", "cond"]].first().round(4))
