"""Error budget for a Boyle's-law cap on the sampling tube (air-pycnometer principle,
DIN 18121-2 section 7): oven-free water content and dry density from one weighing and one
pressure equalisation, given the grain specific gravity Gs.

  gas volume in sample chamber  Vg = Vr (P1 - P2) / (P2 - P0)
  air-filled porosity           na = (Vg - Vdead) / V
  dry density                   rho_d = Gs/(Gs-1) * (rho_bulk - rho_w (1 - na))
  water content                 w = rho_bulk / rho_d - 1
"""
import os
import numpy as np
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
os.makedirs(OUT, exist_ok=True)
V = 944.0          # cm3, tube volume (1/30 ft3)
VR = 300.0         # cm3 reference chamber
VDEAD = 60.0       # cm3 headspace
P0 = 101.3         # kPa abs


def simulate(gs, rho_d, w, sd_gs, sd_p_frac, sd_t_K, sd_v_frac=0.002, sd_m_g=0.5, n=200000, seed=1):
    rng = np.random.default_rng(seed)
    rho_b = rho_d * (1 + w)
    na = 1 - rho_d / gs - rho_d * w
    vg = VDEAD + na * V
    p1 = P0 + 150.0
    p2 = (p1 * VR + P0 * vg) / (VR + vg)
    # measured quantities
    fs = 250.0
    p0m = P0 + rng.normal(0, sd_p_frac * fs, n)
    p1m = p1 + rng.normal(0, sd_p_frac * fs, n)
    # incomplete thermal equilibrium after expansion: P2 off by dT/T
    p2m = p2 * (1 + rng.normal(0, sd_t_K / 295.0, n)) + rng.normal(0, sd_p_frac * fs, n)
    vgm = VR * (p1m - p2m) / (p2m - p0m)
    vm = V * (1 + rng.normal(0, sd_v_frac, n))                 # trimming/volume error
    nam = (vgm - VDEAD) / vm
    rho_bm = (rho_b * V + rng.normal(0, sd_m_g, n)) / vm
    gsm = gs + rng.normal(0, sd_gs, n)
    rho_dm = gsm / (gsm - 1) * (rho_bm - (1 - nam))
    wm = rho_bm / rho_dm - 1
    return dict(na_true=na, sd_na_pctvol=100 * nam.std(), sd_rho_d_pcf=62.43 * rho_dm.std(),
                bias_rho_d_pcf=62.43 * (rho_dm.mean() - rho_d), sd_w_pts=100 * wm.std())


if __name__ == "__main__":
    rows = []
    cases = [("quartz sand, Gs known to 0.01", 2.65, 1.76, 0.08, 0.01),
             ("lean clay, Gs assumed (sd 0.03)", 2.70, 1.76, 0.16, 0.03),
             ("lean clay, Gs measured once (sd 0.01)", 2.70, 1.76, 0.16, 0.01)]
    for label, gs, rd, w, sdg in cases:
        for sens, sp, st in (("0.05 % FS sensor, 0.1 K", 0.0005, 0.1), ("0.25 % FS sensor, 0.5 K", 0.0025, 0.5)):
            r = simulate(gs, rd, w, sdg, sp, st)
            rows.append(dict(case=label, pressure_chain=sens, **r))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "pycnometer_budget.csv"), index=False)
    pd.set_option("display.width", 220)
    print(df.round(3).to_string(index=False))
