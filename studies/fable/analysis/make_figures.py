"""make_figures.py — Figures from the results/*.csv files (run after the analysis scripts)."""
import os, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from soil_models import State, Soil, Instrument, impedance, complex_permittivity, default_frequencies, PCF_PER_GCC

HERE = os.path.dirname(__file__)
RES = os.path.join(HERE, "results")
FIG = os.path.join(HERE, "figures")
os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.size": 9, "figure.dpi": 130})


def fig_spectra():
    f = default_frequencies(60, 1e3, 1e8)
    so = Soil(clay=0.15, ssa_clay=150, sigma_w=0.05)
    ins = Instrument(two_electrode=False)
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
    base = State(1.85, 0.12)
    Z0 = impedance(f, base, so, ins)
    variants = {"+3.1 pcf (rho_d 1.85→1.90)": (State(1.90, 0.12), so),
                "+1 pt water (w 0.12→0.13)": (State(1.85, 0.13), so),
                "pore EC ×1.2": (base, Soil(clay=0.15, ssa_clay=150, sigma_w=0.06)),
                "+5 °C": (State(1.85, 0.12, 25.0), so),
                "clay +0.05": (base, Soil(clay=0.20, ssa_clay=150, sigma_w=0.05))}
    for lab, (st, s) in variants.items():
        Z = impedance(f, st, s, ins)
        ax[0].semilogx(f, 100 * (np.abs(Z) / np.abs(Z0) - 1), label=lab)
        ax[1].semilogx(f, np.degrees(np.angle(Z) - np.angle(Z0)), label=lab)
    ax[0].set_ylabel("Δ|Z| (%)"); ax[1].set_ylabel("Δ phase (deg)")
    for a in ax:
        a.set_xlabel("frequency (Hz)"); a.grid(alpha=.3); a.axhline(0, color="k", lw=.5)
    ax[0].legend(fontsize=7)
    fig.suptitle("Spectral fingerprint of a 3.1 pcf density change vs common confounders (4-electrode, SM/CL-type soil)")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig1_sensitivity_spectra.png")); plt.close(fig)


def fig_crb():
    df = pd.read_csv(os.path.join(RES, "identifiability_sweep.csv"))
    sub = df[(df.freqs == "20f_1k-50M") & (df.electrodes == "4E")]
    order = ["UNIVERSAL", "SOIL_FAMILY", "PROJECT_SPECIFIC", "PROJECT_TIGHT", "ORACLE"]
    piv = sub.groupby(["soil", "regime"]).sd_rho_d_pcf.median().unstack()[order]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    piv.plot(kind="bar", ax=ax, logy=True)
    ax.axhline(1.0, color="r", ls="--", lw=1, label="~1 pcf: useful pass/fail")
    ax.axhline(18.7, color="gray", ls=":", lw=1, label="prior (no information)")
    ax.set_ylabel("CRB 1σ on dry density (pcf, log)"); ax.set_xlabel("")
    ax.set_title("Best-achievable dry-density uncertainty vs calibration regime (20-pt sweep 1 kHz–50 MHz, 4E)")
    ax.legend(fontsize=7, ncol=2); ax.grid(axis="y", alpha=.3)
    plt.xticks(rotation=15)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig2_crb_by_regime.png")); plt.close(fig)


def fig_transfer():
    df = pd.read_csv(os.path.join(RES, "calibration_transfer.csv"))
    df = df[~df.scenario.str.startswith("clay") | (df.soil != "SP sand")]  # SP clay step is a model artefact (see notes)
    piv = df.pivot(index="scenario", columns="soil", values="rmse_pcf")
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    piv.plot(kind="barh", ax=ax, logx=True)
    ax.axvline(1.0, color="r", ls="--", lw=1); ax.axvline(3.0, color="orange", ls="--", lw=1)
    ax.set_xlabel("RMSE of dry density (pcf, log) — Purdue-type 2-observable calibration applied in the field")
    ax.set_title("Calibration transfer: what happens when field conditions drift from the lab calibration")
    ax.grid(axis="x", alpha=.3)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig3_calibration_transfer.png")); plt.close(fig)


def fig_acceptance():
    df = pd.read_csv(os.path.join(RES, "acceptance_curves.csv"))
    b0 = df[(df.bias_pcf == 0) & (df.guard_pcf == 0)]
    gb = df[(df.bias_pcf == 0) & (df.guard_rule == "1.645*s")]
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.plot(b0.s_pcf, 100 * b0.false_pass, "o-", label="false PASS of deficient lifts (no guard band)")
    ax.plot(b0.s_pcf, 100 * b0.false_fail, "s-", label="false FAIL of adequate lifts (no guard band)")
    ax.plot(gb.s_pcf, 100 * gb.false_fail, "s--", label="false FAIL with 1.645·s guard band (false pass ≤ ~2 %)")
    ax.axvspan(0.3, 0.5, color="g", alpha=.15, label="nuclear gauge repeatability (D6938)")
    ax.axvspan(2.7, 3.9, color="r", alpha=.12, label="calibrated EDG/SDG field RMSE (DE, ERDC)")
    ax.set_xlabel("gauge total error SD (pcf)"); ax.set_ylabel("rate (%)"); ax.grid(alpha=.3)
    ax.set_title("Pass/fail utility at a 95 % Proctor specification (120 pcf max)")
    ax.legend(fontsize=7)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig4_acceptance_rates.png")); plt.close(fig)


def fig_electronics():
    p = os.path.join(RES, "electronics_mc.csv")
    if not os.path.exists(p):
        return
    df = pd.read_csv(p)
    piv = df.pivot(index="case", columns="soil", values="sd_pcf")
    fig, ax = plt.subplots(figsize=(8, 3.8))
    piv.plot(kind="barh", ax=ax)
    ax.axvline(1.0, color="r", ls="--", lw=1)
    ax.set_xlabel("SD of dry-density error (pcf) with PERFECT soil model — instrument + contact + T(±1 °C) only")
    ax.set_title("Instrument floor by front-end quality and electrode scheme")
    ax.grid(axis="x", alpha=.3)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig5_instrument_floor.png")); plt.close(fig)


def fig_loss_tangent():
    f = default_frequencies(80, 1e4, 1e9)
    fig, ax = plt.subplots(figsize=(7, 3.4))
    for lab, so, st in [("SP sand, σw 0.02", Soil(clay=0.02, ssa_clay=20, sigma_w=0.02), State(1.80, 0.10)),
                        ("SM, σw 0.05", Soil(clay=0.08, ssa_clay=60, sigma_w=0.05), State(1.90, 0.11)),
                        ("CL, σw 0.10", Soil(clay=0.30, ssa_clay=120, sigma_w=0.10), State(1.75, 0.15)),
                        ("CH, σw 0.20", Soil(clay=0.50, ssa_clay=500, sigma_w=0.20), State(1.55, 0.22))]:
        eps_r, sig, _ = complex_permittivity(f, st, so)
        tand = sig / (2 * np.pi * f * 8.854e-12 * eps_r)
        ax.loglog(f, tand, label=lab)
    ax.axhline(1, color="k", ls="--", lw=.8); ax.text(1.2e4, 1.15, "tan δ = 1: permittivity becomes visible", fontsize=7)
    ax.axvline(2e5, color="gray", ls=":", lw=1); ax.text(2.2e5, 300, "AD5940 max (200 kHz)", fontsize=7, rotation=90)
    ax.axvline(3e6, color="gray", ls=":", lw=1); ax.text(3.3e6, 300, "EDG 3 MHz", fontsize=7, rotation=90)
    ax.axvline(4e7, color="gray", ls=":", lw=1); ax.text(4.4e7, 300, "SDG upper 40 MHz", fontsize=7, rotation=90)
    ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("loss tangent σ/(ωε₀ε′)"); ax.grid(alpha=.3); ax.legend(fontsize=7)
    ax.set_title("Compacted soils are conductors, not dielectrics, below ~10–100 MHz")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig0_loss_tangent.png")); plt.close(fig)


if __name__ == "__main__":
    fig_loss_tangent(); fig_spectra(); fig_crb(); fig_transfer(); fig_acceptance(); fig_electronics()
    print("figures written to", FIG, os.listdir(FIG))
