"""
degeneracy_search.py — Find pairs of physically different soils/states whose impedance spectra are
indistinguishable within realistic electronics noise.

METHOD
    Take a reference soil A at state (rho_d_A, w_A). Constrain soil B to have dry density
    rho_d_B = rho_d_A ± delta (delta = 3, 5 pcf). Optimize B's other parameters (w, sigma_w, clay,
    ssa_clay, eps_s, alpha, mw_gain, T within a thermistor tolerance) to minimize the chi-square
    distance between the two 20-point (1 kHz–100 MHz) magnitude+phase spectra:
        chi2 = sum_i ((y_A,i - y_B,i)/sigma_i)^2
    with sigma_i the noise model from soil_models.noise_sigma (0.3 % / 0.3° to 10 MHz).
    If chi2/N_obs <~ 1 the two are indistinguishable in a single measurement; if chi2/N_obs < 4 they
    are distinguishable only with heavy averaging and perfect calibration.

    Two searches per reference:
      (i) B may differ from A in any soil parameter within the SOIL_FAMILY bounds (same USCS group)
      (ii) B restricted to PROJECT-level bounds (same borrow pit; only pore water EC ±25 %, clay ±0.02, T ±1 °C)
    This shows how much freedom the confounders need to swallow a 3–5 pcf density difference.

OUTPUT: results/degeneracy_pairs.csv
"""
from __future__ import annotations
import numpy as np, pandas as pd, os
from scipy.optimize import minimize
from soil_models import (State, Soil, Instrument, pack, forward, noise_sigma, PARAM_NAMES, PCF_PER_GCC,
                         default_frequencies)

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
F = default_frequencies(20, 1e3, 1e8)
SIG = noise_sigma(F)
FREE = ["w", "T", "log_sigma_w", "clay", "ssa_clay", "eps_s", "alpha", "mw_gain"]
IDX = [PARAM_NAMES.index(n) for n in FREE]

BOUNDS = {
    "family":  dict(w=(0.0, 0.10), T=(1.0, 1.0), log_sigma_w=(0.7, 0.7), clay=(0.05, 0.05), ssa_clay=(60, 60),
                    eps_s=(0.4, 0.4), alpha=(0.06, 0.06), mw_gain=(0.3, 0.3)),
    "project": dict(w=(0.0, 0.10), T=(1.0, 1.0), log_sigma_w=(0.22, 0.22), clay=(0.02, 0.02), ssa_clay=(20, 20),
                    eps_s=(0.15, 0.15), alpha=(0.02, 0.02), mw_gain=(0.1, 0.1)),
}


def chi2(pB, yA, two_e):
    yB = forward(pB, F, two_e)
    return float(np.sum(((yA - yB) / SIG) ** 2))


def search(so_A: Soil, st_A: State, delta_pcf: float, level: str, two_e=False, n_starts=6, seed=0):
    rng = np.random.default_rng(seed)
    ins = Instrument(two_electrode=two_e)
    pA = pack(st_A, so_A, ins)
    yA = forward(pA, F, two_e)
    bnd = BOUNDS[level]
    lo = pA.copy(); hi = pA.copy()
    for n in FREE:
        i = PARAM_NAMES.index(n)
        lo[i] = pA[i] - bnd[n][0]; hi[i] = pA[i] + bnd[n][1]
    lo[PARAM_NAMES.index("clay")] = max(lo[PARAM_NAMES.index("clay")], 0.0)
    lo[PARAM_NAMES.index("w")] = max(lo[PARAM_NAMES.index("w")], 0.01)
    lo[PARAM_NAMES.index("ssa_clay")] = max(lo[PARAM_NAMES.index("ssa_clay")], 10.0)
    lo[PARAM_NAMES.index("alpha")] = max(lo[PARAM_NAMES.index("alpha")], 0.35)
    lo[PARAM_NAMES.index("mw_gain")] = max(lo[PARAM_NAMES.index("mw_gain")], 0.1)

    best = None
    for s in range(n_starts):
        x0 = np.array([pA[i] for i in IDX]) if s == 0 else np.array([rng.uniform(lo[i], hi[i]) for i in IDX])

        def obj(x):
            pB = pA.copy()
            pB[PARAM_NAMES.index("rho_d")] = pA[0] + delta_pcf / PCF_PER_GCC
            for k, i in enumerate(IDX):
                pB[i] = np.clip(x[k], lo[i], hi[i])
            return chi2(pB, yA, two_e)

        r = minimize(obj, x0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-6, fatol=1e-4))
        if best is None or r.fun < best.fun:
            best = r
    pB = pA.copy(); pB[0] = pA[0] + delta_pcf / PCF_PER_GCC
    for k, i in enumerate(IDX):
        pB[i] = np.clip(best.x[k], lo[i], hi[i])
    stB, soB, _ = __import__("soil_models").unpack(pB, two_e)
    return dict(chi2_per_obs=best.fun / yA.size,
                A_rho_d_pcf=st_A.rho_d * PCF_PER_GCC, B_rho_d_pcf=stB.rho_d * PCF_PER_GCC,
                A_w=st_A.w, B_w=stB.w, A_T=st_A.T, B_T=stB.T,
                A_sigma_w=so_A.sigma_w, B_sigma_w=soB.sigma_w, A_clay=so_A.clay, B_clay=soB.clay,
                A_ssa=so_A.ssa_clay, B_ssa=soB.ssa_clay, A_eps_s=so_A.eps_s, B_eps_s=soB.eps_s,
                A_alpha=so_A.alpha, B_alpha=soB.alpha,
                A_rho_wet_pcf=st_A.rho_wet * PCF_PER_GCC, B_rho_wet_pcf=stB.rho_wet * PCF_PER_GCC)


if __name__ == "__main__":
    pd.set_option("display.width", 250, "display.max_columns", 40)
    refs = {
        "SP sand":       (Soil(clay=0.02, ssa_clay=20, sigma_w=0.02, eps_s=4.6), State(1.80, 0.10)),
        "SM silty sand": (Soil(clay=0.08, ssa_clay=60, sigma_w=0.05, eps_s=4.8), State(1.90, 0.11)),
        "CL lean clay":  (Soil(clay=0.30, ssa_clay=120, sigma_w=0.10, eps_s=5.0), State(1.75, 0.15)),
        "CH fat clay":   (Soil(clay=0.50, ssa_clay=500, sigma_w=0.20, eps_s=5.2), State(1.55, 0.22)),
    }
    rows = []
    for name, (so, st) in refs.items():
        for level in ("project", "family"):
            for delta in (-5.0, -3.0, +3.0, +5.0):
                for two_e in (False,):
                    r = search(so, st, delta, level, two_e)
                    r.update(soil=name, level=level, delta_pcf=delta, electrodes="2E" if two_e else "4E")
                    rows.append(r)
                    print(f"{name:14s} {level:8s} d={delta:+.0f} pcf  chi2/N={r['chi2_per_obs']:.3f}  "
                          f"B: w={r['B_w']:.3f} sw={r['B_sigma_w']:.3f} clay={r['B_clay']:.3f} eps_s={r['B_eps_s']:.2f} T={r['B_T']:.1f}")
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "degeneracy_pairs.csv"), index=False)
    print("\nchi2/N <= 1  => indistinguishable in one measurement; <= 4 => marginal.")
    print(df.pivot_table(index=["soil", "level"], columns="delta_pcf", values="chi2_per_obs").round(2))
