"""
identifiability.py — Fisher-information / Cramér-Rao analysis of whether dry density is
recoverable from multi-frequency impedance spectra under different calibration regimes.

METHOD
    For a soil state p (13 parameters, see soil_models.PARAM_NAMES) compute the Jacobian J of
    the observable vector y = [ln|Z(f_i)|, phase(f_i)] and the Fisher information
        I = J^T Sigma^-1 J
    with Sigma the electronics noise covariance. Prior knowledge from calibration is represented
    as a Gaussian prior with diagonal covariance P, giving the Bayesian CRB
        Cov(p_hat) >= (I + P^-1)^-1.
    The square root of the [rho_d, rho_d] element is the best achievable 1-sigma uncertainty on
    dry density for an UNBIASED estimator given that information — i.e., an optimistic bound.
    Any real algorithm (regression, neural net, whatever) cannot beat it.

CALIBRATION REGIMES (prior widths, 1-sigma)
    UNIVERSAL         : no soil knowledge. sigma_w factor e^1.0, clay ±0.20, ssa_clay ±250, eps_s ±1.2,
                        alpha ±0.12, mw_gain ±0.6; T from thermistor ±1 °C; instrument nuisances
                        k_cell ±3 %, C_par ±3 pF, R_c ±200 ohm, C_dl factor e^1.
    SOIL_FAMILY       : soil classified (USCS group + index tests): clay ±0.05, ssa_clay ±60,
                        eps_s ±0.4, alpha ±0.06, mw_gain ±0.3; sigma_w still factor e^0.7.
    PROJECT_SPECIFIC  : Proctor-mold electrical calibration on the actual borrow: clay ±0.02,
                        ssa_clay ±20, eps_s ±0.15, alpha ±0.02, mw_gain ±0.1, sigma_w factor e^0.25
                        (pore water can still differ between lab and field).
    ORACLE            : all soil and instrument nuisances known exactly (only rho_d, w, T free).
                        This is the physics floor set by electronics noise alone.

FREQUENCY SETS compared: single 3 MHz; 3 frequencies (100 kHz, 3 MHz, 50 MHz); 20-pt sweep 1 kHz–50 MHz;
    20-pt sweep 1 kHz–100 MHz; also magnitude-only vs magnitude+phase.

OUTPUT: results/identifiability_*.csv and a printed summary. Densities reported in pcf.
"""
from __future__ import annotations
import numpy as np, pandas as pd, itertools, os
from soil_models import (State, Soil, Instrument, pack, jacobian, noise_sigma, PARAM_NAMES,
                         PCF_PER_GCC, default_frequencies)

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)

BIG_R, BIG_W = 0.30, 0.10  # weak priors on rho_d (±0.30 g/cc ≈ ±19 pcf) and w (±10 pts): a gauge never
                           # needs to consider values outside this; CRB cannot exceed these

PRIORS = {
    "UNIVERSAL":        dict(rho_d=BIG_R, w=BIG_W, T=1.0, log_sigma_w=1.0, clay=0.20, ssa_clay=250, eps_s=1.2, alpha=0.12, mw_gain=0.6,
                             log_k_cell=0.03, C_par_pF=3.0, R_c=200, log_C_dl=1.0),
    "SOIL_FAMILY":      dict(rho_d=BIG_R, w=BIG_W, T=1.0, log_sigma_w=0.7, clay=0.05, ssa_clay=60, eps_s=0.4, alpha=0.06, mw_gain=0.3,
                             log_k_cell=0.03, C_par_pF=3.0, R_c=200, log_C_dl=1.0),
    "PROJECT_SPECIFIC": dict(rho_d=BIG_R, w=BIG_W, T=1.0, log_sigma_w=0.25, clay=0.02, ssa_clay=20, eps_s=0.15, alpha=0.02, mw_gain=0.1,
                             log_k_cell=0.03, C_par_pF=3.0, R_c=200, log_C_dl=1.0),
    "PROJECT_TIGHT":    dict(rho_d=BIG_R, w=BIG_W, T=0.5, log_sigma_w=0.10, clay=0.01, ssa_clay=10, eps_s=0.10, alpha=0.01, mw_gain=0.05,
                             log_k_cell=0.005, C_par_pF=0.5, R_c=50, log_C_dl=0.5),
    "ORACLE":           dict(rho_d=BIG_R, w=BIG_W, T=1e-6, log_sigma_w=1e-6, clay=1e-6, ssa_clay=1e-6, eps_s=1e-6, alpha=1e-6, mw_gain=1e-6,
                             log_k_cell=1e-6, C_par_pF=1e-6, R_c=1e-6, log_C_dl=1e-6),
}

FREQ_SETS = {
    "1f_3MHz": np.array([3e6]),
    "3f_0.1_3_50MHz": np.array([1e5, 3e6, 5e7]),
    "20f_1k-50M": default_frequencies(20, 1e3, 5e7),
    "20f_1k-100M": default_frequencies(20, 1e3, 1e8),
    "40f_1k-100M": default_frequencies(40, 1e3, 1e8),
}


def crb(p, f, prior: dict, two_electrode=True, use_phase=True, noise_scale=1.0):
    J = jacobian(p, f, two_electrode)
    sig = noise_sigma(f) * noise_scale
    if not use_phase:
        n = f.size
        J = J[:n]
        sig = sig[:n]
    Winv = np.diag(1 / sig**2)
    I = J.T @ Winv @ J
    Pinv = np.diag([1 / prior[n]**2 for n in PARAM_NAMES])
    C = np.linalg.inv(I + Pinv)
    sd = np.sqrt(np.clip(np.diag(C), 0, None))
    out = dict(zip(PARAM_NAMES, sd))
    # dry density in pcf; wet density sd via delta method
    i_r, i_w = PARAM_NAMES.index("rho_d"), PARAM_NAMES.index("w")
    rho_d, w = p[i_r], p[i_w]
    g = np.zeros(len(p)); g[i_r] = 1 + w; g[i_w] = rho_d
    out["sd_rho_d_pcf"] = sd[i_r] * PCF_PER_GCC
    out["sd_rho_wet_pcf"] = np.sqrt(g @ C @ g) * PCF_PER_GCC
    out["sd_w_pct"] = sd[i_w] * 100
    # correlation between rho_d and w estimates (degeneracy indicator)
    out["corr_rho_d_w"] = C[i_r, i_w] / (sd[i_r] * sd[i_w] + 1e-30)
    return out


def sweep():
    rows = []
    soils = {
        "SP clean sand":      Soil(clay=0.02, ssa_clay=20, sigma_w=0.02, eps_s=4.6),
        "SM silty sand":      Soil(clay=0.08, ssa_clay=60, sigma_w=0.05, eps_s=4.8),
        "CL lean clay":       Soil(clay=0.30, ssa_clay=120, sigma_w=0.10, eps_s=5.0),
        "CH fat clay":        Soil(clay=0.50, ssa_clay=500, sigma_w=0.20, eps_s=5.2),
        "GW-GC gravel":       Soil(clay=0.05, ssa_clay=60, sigma_w=0.03, eps_s=6.0),
        "SP saline":          Soil(clay=0.02, ssa_clay=20, sigma_w=0.5, eps_s=4.6),
    }
    states = [State(1.70, 0.10), State(1.85, 0.12), State(2.00, 0.08), State(1.60, 0.20)]
    for (sname, so), st, (fname, f), (regime, prior), two_e in itertools.product(
            soils.items(), states, FREQ_SETS.items(), PRIORS.items(), [True, False]):
        if fname not in ("20f_1k-50M", "1f_3MHz", "3f_0.1_3_50MHz", "20f_1k-100M") and regime not in ("PROJECT_SPECIFIC","PROJECT_TIGHT"):
            continue
        ins = Instrument(two_electrode=two_e)
        p = pack(st, so, ins)
        r = crb(p, f, prior, two_electrode=two_e)
        rows.append(dict(soil=sname, rho_d=st.rho_d, w=st.w, freqs=fname, regime=regime,
                         electrodes="2E" if two_e else "4E", **{k: r[k] for k in
                         ("sd_rho_d_pcf", "sd_rho_wet_pcf", "sd_w_pct", "corr_rho_d_w")}))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "identifiability_sweep.csv"), index=False)
    return df


def phase_value(df_base_soil=Soil(clay=0.15, ssa_clay=150, sigma_w=0.05)):
    """Does phase (i.e., permittivity) information matter? Compare mag-only vs mag+phase."""
    rows = []
    st = State(1.85, 0.12)
    for regime in ("PROJECT_SPECIFIC", "PROJECT_TIGHT", "ORACLE"):
        for fname, f in FREQ_SETS.items():
            for use_phase in (True, False):
                p = pack(st, df_base_soil, Instrument(two_electrode=False))
                r = crb(p, f, PRIORS[regime], two_electrode=False, use_phase=use_phase)
                rows.append(dict(regime=regime, freqs=fname, phase=use_phase, sd_rho_d_pcf=r["sd_rho_d_pcf"],
                                 sd_w_pct=r["sd_w_pct"], corr=r["corr_rho_d_w"]))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "identifiability_phase_value.csv"), index=False)
    return df


def noise_scaling():
    """How does the CRB on rho_d scale with electronics noise (project-specific regime)?"""
    rows = []
    st, so = State(1.85, 0.12), Soil(clay=0.15, ssa_clay=150, sigma_w=0.05)
    f = FREQ_SETS["20f_1k-100M"]
    for scale in (0.3, 1, 3, 10):
        for regime in ("ORACLE", "PROJECT_TIGHT", "PROJECT_SPECIFIC", "SOIL_FAMILY", "UNIVERSAL"):
            r = crb(pack(st, so, Instrument(two_electrode=False)), f, PRIORS[regime], two_electrode=False, noise_scale=scale)
            rows.append(dict(noise_scale=scale, regime=regime, sd_rho_d_pcf=r["sd_rho_d_pcf"], sd_w_pct=r["sd_w_pct"]))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "identifiability_noise_scaling.csv"), index=False)
    return df


def instrument_only():
    """Instrument-side floor: soil parameters exact; only T, geometry, parasitics, contact uncertain.
    Quoted in ELECTRONICS.md §4 and PHYSICS.md §2.4."""
    f = FREQ_SETS["20f_1k-100M"]
    soils = {"SP sand": (Soil(clay=0.02, ssa_clay=20, sigma_w=0.02, eps_s=4.6), State(1.80, 0.10)),
             "SM silty sand": (Soil(clay=0.08, ssa_clay=60, sigma_w=0.05, eps_s=4.8), State(1.90, 0.11)),
             "CL lean clay": (Soil(clay=0.30, ssa_clay=120, sigma_w=0.10, eps_s=5.0), State(1.75, 0.15))}
    base = dict(rho_d=BIG_R, w=BIG_W, log_sigma_w=1e-6, clay=1e-6, ssa_clay=1e-6, eps_s=1e-6, alpha=1e-6, mw_gain=1e-6)
    cases = {"all exact": dict(T=1e-6, log_k_cell=1e-6, C_par_pF=1e-6, R_c=1e-6, log_C_dl=1e-6),
             "T +-1C only": dict(T=1.0, log_k_cell=1e-6, C_par_pF=1e-6, R_c=1e-6, log_C_dl=1e-6),
             "T +-0.2C only": dict(T=0.2, log_k_cell=1e-6, C_par_pF=1e-6, R_c=1e-6, log_C_dl=1e-6),
             "k_cell +-0.5% only": dict(T=1e-6, log_k_cell=0.005, C_par_pF=1e-6, R_c=1e-6, log_C_dl=1e-6),
             "C_par +-2pF only": dict(T=1e-6, log_k_cell=1e-6, C_par_pF=2.0, R_c=1e-6, log_C_dl=1e-6),
             "all instr: T1, k0.5%, Cp2pF, Rc200, Cdl e": dict(T=1.0, log_k_cell=0.005, C_par_pF=2.0, R_c=200, log_C_dl=1.0),
             "all instr: T0.2, k0.2%, Cp2pF, Rc200, Cdl e": dict(T=0.2, log_k_cell=0.002, C_par_pF=2.0, R_c=200, log_C_dl=1.0)}
    rows = []
    for cname, extra in cases.items():
        pr = dict(base, **extra)
        for sname, (so, st) in soils.items():
            r = crb(pack(st, so, Instrument(two_electrode=False)), f, pr, two_electrode=False)
            rows.append(dict(case=cname, soil=sname, sd_rho_d_pcf=r["sd_rho_d_pcf"], sd_w_pct=r["sd_w_pct"]))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "identifiability_instrument_only.csv"), index=False)
    return df


def sensitivity_table():
    """Normalized sensitivities: % change of |Z| and change of phase (deg) at selected f for
    a +0.05 g/cm³ (3.1 pcf) density step vs +1 % gravimetric water vs ×1.2 sigma_w vs +5 °C vs +0.05 clay."""
    st, so, ins = State(1.85, 0.12), Soil(clay=0.15, ssa_clay=150, sigma_w=0.05), Instrument(two_electrode=False)
    f = np.array([1e4, 1e5, 1e6, 3e6, 1e7, 3e7, 1e8])
    p0 = pack(st, so, ins)
    from soil_models import forward
    y0 = forward(p0, f, False)
    steps = {"rho_d +0.05 g/cc (+3.1 pcf)": ("rho_d", 0.05), "w +0.01 (+1 pt)": ("w", 0.01),
             "sigma_w x1.2": ("log_sigma_w", np.log(1.2)), "T +5 C": ("T", 5.0), "clay +0.05": ("clay", 0.05),
             "eps_s +0.5": ("eps_s", 0.5), "C_par +2 pF": ("C_par_pF", 2.0), "k_cell +2%": ("log_k_cell", np.log(1.02))}
    rows = []
    for label, (name, d) in steps.items():
        p = p0.copy(); p[PARAM_NAMES.index(name)] += d
        y = forward(p, f, False)
        n = f.size
        for i, fi in enumerate(f):
            rows.append(dict(perturbation=label, f_Hz=fi, dmag_pct=100 * (y[i] - y0[i]), dphase_deg=np.degrees(y[n + i] - y0[n + i])))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "sensitivity_table.csv"), index=False)
    return df


if __name__ == "__main__":
    pd.set_option("display.width", 200, "display.max_rows", 500)
    print("=== Sensitivity of observables to unit perturbations (4-electrode, CL-ish soil, 1.85 g/cc, w=12%) ===")
    s = sensitivity_table()
    piv = s.pivot(index="perturbation", columns="f_Hz", values="dmag_pct").round(2)
    print("d|Z| (%):\n", piv)
    piv2 = s.pivot(index="perturbation", columns="f_Hz", values="dphase_deg").round(2)
    print("dphase (deg):\n", piv2)

    print("\n=== CRB on dry density (pcf) — 20-pt sweep 1 kHz–50 MHz, by soil × regime × electrodes ===")
    df = sweep()
    sub = df[df.freqs == "20f_1k-50M"]
    print(sub.groupby(["regime", "electrodes"]).sd_rho_d_pcf.describe()[["min", "50%", "max"]].round(2))
    print("\nBy soil (project-specific, 4E, 20f 1k-50M):")
    print(sub[(sub.regime == "PROJECT_SPECIFIC") & (sub.electrodes == "4E")][["soil", "rho_d", "w", "sd_rho_d_pcf", "sd_w_pct", "corr_rho_d_w"]].round(2).to_string(index=False))
    print("\nBy soil (PROJECT_TIGHT, 4E, 20f 1k-50M):")
    print(sub[(sub.regime == "PROJECT_TIGHT") & (sub.electrodes == "4E")][["soil", "rho_d", "w", "sd_rho_d_pcf", "sd_w_pct", "corr_rho_d_w"]].round(2).to_string(index=False))
    print("\nEffect of frequency set (project-specific, 4E, all soils, median sd_rho_d_pcf):")
    print(df[(df.regime == "PROJECT_SPECIFIC") & (df.electrodes == "4E")].groupby("freqs").sd_rho_d_pcf.median().round(2))

    print("\n=== Value of phase information ===")
    print(phase_value().round(2).to_string(index=False))
    print("\n=== Noise scaling ===")
    print(noise_scaling().round(2).to_string(index=False))
    print("\n=== Instrument-only floor (soil exact) ===")
    print(instrument_only().pivot(index="case", columns="soil", values="sd_rho_d_pcf").round(2))
