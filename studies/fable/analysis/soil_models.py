"""
soil_models.py — Forward electrical model of compacted soil for identifiability analysis.

PURPOSE
    Generate physically plausible complex impedance spectra Z(f) for a two- or four-electrode
    soil cell as a function of soil state (dry density, gravimetric water content), soil
    composition (clay fraction, clay mineral specific surface, solid permittivity), pore-water
    conductivity, temperature, and instrument nuisance parameters (cell constant, parasitic
    capacitance, electrode contact/double-layer impedance).

    This is NOT a validated soil model. It is a synthesis of published relationships,
    each labelled below as FACT (published relationship with cited coefficients),
    INFERENCE (a defensible extension) or ASSUMPTION (a parameter we had to choose).
    Its job is to expose the STRUCTURE of the inverse problem — which parameters move the
    spectrum in which direction and by how much — not to predict any specific soil.

RELATIONSHIPS USED
    Permittivity of free water vs temperature: Malmberg & Maryott (1956) polynomial. FACT.
    Bulk high-frequency permittivity: CRIM / Birchak refractive-index mixing, alpha = 0.5
        (Roth et al. 1990, WRR 26:2267). FACT. Alpha is soil-dependent (0.4–0.8 reported,
        Acta Geotechnica 2019) — exposed as a parameter.
    Solid permittivity: Dobson et al. 1985 use eps_s = 4.7 for rho_s = 2.65; mineral range
        ~4–9 (quartz 4.5, feldspar ~6, calcite ~8, iron oxides higher). FACT (range), parameter here.
    Bound water: monolayer mass fraction ≈ SSA(m²/g) × 3e-4 g/g per layer (0.3 nm water layer).
        INFERENCE from geometry. Bound-water permittivity ~ 20 at RF: ASSUMPTION (Dobson-type
        models use bound-water eps well below free water).
    Bulk DC conductivity: Archie form sigma_b = sigma_w * phi^m * S^n + sigma_s, m=1.5, n=2
        (Friedman 2005 review: m 1.3–1.8, n 1.5–2.5 for soils). FACT (form and ranges).
    Surface conductivity: Rhoades et al. 1989 EC_s (dS/m) = 0.0247·%clay − 0.0236, scaled by
        solid volume fraction (Revil 2017: surface conductivity ∝ CEC·(1−phi)). FACT + INFERENCE.
    Temperature coefficient of conductivity: ≈ 2 %/°C (Friedman 2005; Ma et al. 2011). FACT.
    Maxwell-Wagner dispersion: Cole-Cole term, relaxation time tau_MW ≈ g · eps0·eps_hf/sigma_b
        (the Maxwell-Wagner time constant of a conductive inclusion in a dielectric), with a
        geometric factor g and strength growing with sigma_b and clay content (Chen & Or 2006
        show MW enhancement of eps' below ~1 GHz scales with EC). Form FACT, coefficients ASSUMPTION.
    Bound-water relaxation: Cole-Cole term, tau ≈ 2–10 ns (Wagner et al. 2007). FACT (range).
    Electrode polarization (2-electrode only): series R_c + 1/(jωC_dl) per electrode.
        Double-layer capacitance of steel in moist soil of order 10–100 µF (ASSUMPTION, typical
        electrochemistry values ~20–50 µF/cm² × few cm²).
    Parasitic capacitance: fixed capacitance in parallel with the soil cell, 5–20 pF (ASSUMPTION;
        typical for cabled electrodes and PCB traces).

UNITS
    rho in g/cm³, w gravimetric (dimensionless), sigma in S/m, T in °C, f in Hz.
"""
from __future__ import annotations
import numpy as np
from dataclasses import dataclass, field, asdict

EPS0 = 8.8541878128e-12
RHO_W = 1.0  # g/cm³
PCF_PER_GCC = 62.428  # 1 g/cm³ = 62.428 lb/ft³


def eps_water(T_c: float) -> float:
    """Static relative permittivity of free water vs temperature (Malmberg & Maryott 1956). FACT."""
    T = T_c
    return 87.740 - 0.40008 * T + 9.398e-4 * T**2 - 1.410e-6 * T**3


@dataclass
class Soil:
    """Soil composition parameters (what a 'soil-specific calibration' would pin down)."""
    rho_s: float = 2.65        # specific gravity of solids, g/cm³
    eps_s: float = 4.7         # solid-phase permittivity (4–9 across minerals)
    alpha: float = 0.5         # CRIM exponent (0.4–0.8 reported)
    clay: float = 0.15         # clay mass fraction (0–0.6)
    ssa_clay: float = 150.0    # specific surface of the clay fraction, m²/g (kaolinite ~15–40,
                               # illite ~80–120, smectite 600–800). Bulk SSA = clay*ssa_clay.
    sigma_w: float = 0.05      # pore-water conductivity at 25 °C, S/m (0.01 fresh – 1+ saline)
    archie_m: float = 1.5
    archie_n: float = 2.0
    mw_gain: float = 1.0       # multiplier on Maxwell-Wagner strength (ASSUMPTION)
    eps_bw: float = 20.0       # bound-water permittivity (ASSUMPTION)

    def ssa(self) -> float:
        return self.clay * self.ssa_clay


@dataclass
class State:
    """Compaction state — the quantities the gauge must recover."""
    rho_d: float = 1.80   # dry density g/cm³
    w: float = 0.12       # gravimetric water content
    T: float = 20.0       # soil temperature °C

    @property
    def theta(self) -> float:
        return self.w * self.rho_d / RHO_W

    @property
    def rho_wet(self) -> float:
        return self.rho_d * (1 + self.w)


@dataclass
class Instrument:
    """Electrode / front-end nuisance parameters."""
    k_cell: float = 0.6       # cell constant, m  (Wenner a=0.1 m -> 2*pi*a ≈ 0.63 m)
    C_par: float = 10e-12     # parasitic capacitance across the cell, F
    two_electrode: bool = True
    R_c: float = 100.0        # per-electrode contact resistance, ohm
    C_dl: float = 30e-6       # per-electrode double-layer capacitance, F


def porosity(rho_d: float, rho_s: float) -> float:
    return 1.0 - rho_d / rho_s


def complex_permittivity(f: np.ndarray, st: State, so: Soil) -> tuple[np.ndarray, np.ndarray, float]:
    """
    Returns (eps_real(f), sigma_eff(f)) — effective real permittivity and effective conductivity
    (S/m) including relaxation losses — and the DC bulk conductivity.
    """
    f = np.asarray(f, dtype=float)
    w_ = 2 * np.pi * f
    phi = porosity(st.rho_d, so.rho_s)
    theta = st.theta
    if theta > phi:  # over-saturated: clamp (not physical for compacted soil)
        theta = phi
    S = theta / phi if phi > 0 else 1.0

    # --- bound vs free water partition (INFERENCE) ---
    bw_mass_frac = so.ssa() * 3e-4 * 1.5      # ~1.5 monolayers
    theta_bw = min(theta, bw_mass_frac * st.rho_d / RHO_W)
    theta_fw = theta - theta_bw

    # --- high-frequency (relaxation-free) real permittivity: CRIM with 4 phases (FACT form) ---
    ew = eps_water(st.T)
    a = so.alpha
    eps_hf = (theta_fw * ew**a + theta_bw * so.eps_bw**a + (1 - phi) * so.eps_s**a + (phi - theta) * 1.0**a) ** (1 / a)

    # --- DC conductivity (Archie + surface term) ---
    fT = 1 + 0.020 * (st.T - 25.0)                      # ≈2 %/°C (FACT)
    sigma_w_T = so.sigma_w * fT
    sigma_pore = sigma_w_T * phi**so.archie_m * S**so.archie_n
    ecs_dSm = max(0.0, 0.0247 * (100 * so.clay) - 0.0236)  # Rhoades 1989, dS/m (FACT)
    sigma_s = 0.1 * ecs_dSm * ((1 - phi) / 0.35) * fT       # S/m, scaled by solid fraction (INFERENCE)
    # surface conduction needs water films: taper toward dry
    sigma_s *= min(1.0, S / 0.2)
    sigma_dc = sigma_pore + sigma_s

    # --- Maxwell-Wagner dispersion (Cole-Cole) ---
    tau_mw = 8.0 * EPS0 * eps_hf / max(sigma_dc, 1e-5)     # g=8 geometric factor (ASSUMPTION)
    d_eps_mw = so.mw_gain * (3.0 + 40.0 * so.clay) * np.sqrt(sigma_dc / 0.02) * min(1.0, theta / 0.1)
    cc_mw = d_eps_mw / (1 + (1j * w_ * tau_mw) ** 0.6)

    # --- bound-water relaxation (Cole-Cole) ---
    tau_bw = 4e-9
    d_eps_bw = theta_bw * 40.0                              # ASSUMPTION: strength ∝ bound water volume
    cc_bw = d_eps_bw / (1 + (1j * w_ * tau_bw) ** 0.8)

    eps_c = eps_hf + cc_mw + cc_bw                          # complex, relaxation part
    eps_real = eps_c.real
    sigma_eff = sigma_dc + w_ * EPS0 * (-eps_c.imag)        # losses add to conductivity
    return eps_real, sigma_eff, sigma_dc


def impedance(f: np.ndarray, st: State, so: Soil, ins: Instrument) -> np.ndarray:
    """Complex impedance seen by the front end (ohms)."""
    f = np.asarray(f, dtype=float)
    w_ = 2 * np.pi * f
    eps_r, sig, _ = complex_permittivity(f, st, so)
    Y_soil = ins.k_cell * (sig + 1j * w_ * EPS0 * eps_r)
    Y = Y_soil + 1j * w_ * ins.C_par
    Z = 1 / Y
    if ins.two_electrode:
        Z_c = 2 * (ins.R_c + 1 / (1j * w_ * ins.C_dl))
        Z = Z + Z_c
    return Z


def measurement_vector(f, st, so, ins) -> np.ndarray:
    """Observable vector: [ln|Z| at each f, phase(rad) at each f]."""
    Z = impedance(f, st, so, ins)
    return np.concatenate([np.log(np.abs(Z)), np.angle(Z)])


def default_frequencies(n=20, fmin=1e3, fmax=5e7) -> np.ndarray:
    return np.logspace(np.log10(fmin), np.log10(fmax), n)


def noise_sigma(f, mag_rel=0.003, phase_rad=np.deg2rad(0.3)) -> np.ndarray:
    """
    Per-observable 1-sigma electronics noise (ASSUMPTION, see ELECTRONICS.md):
    0.3 % magnitude and 0.3° phase up to 10 MHz, degrading linearly to 1 %/1° at 50 MHz.
    These are optimistic-but-plausible for an AD5940-class front end after open/short/load
    calibration; the electronics Monte Carlo explores worse cases.
    """
    f = np.asarray(f, dtype=float)
    degrade = 1 + 2.3 * np.clip((f - 1e7) / 4e7, 0, 1)
    return np.concatenate([mag_rel * degrade, phase_rad * degrade])


# -------- parameter vector helpers for identifiability work --------
PARAM_NAMES = ["rho_d", "w", "T", "log_sigma_w", "clay", "ssa_clay", "eps_s", "alpha",
               "mw_gain", "log_k_cell", "C_par_pF", "R_c", "log_C_dl"]


def pack(st: State, so: Soil, ins: Instrument) -> np.ndarray:
    return np.array([st.rho_d, st.w, st.T, np.log(so.sigma_w), so.clay, so.ssa_clay, so.eps_s,
                     so.alpha, so.mw_gain, np.log(ins.k_cell), ins.C_par * 1e12, ins.R_c, np.log(ins.C_dl)])


def unpack(p: np.ndarray, two_electrode=True) -> tuple[State, Soil, Instrument]:
    st = State(rho_d=p[0], w=p[1], T=p[2])
    so = Soil(sigma_w=np.exp(p[3]), clay=p[4], ssa_clay=p[5], eps_s=p[6], alpha=p[7], mw_gain=p[8])
    ins = Instrument(k_cell=np.exp(p[9]), C_par=p[10] * 1e-12, two_electrode=two_electrode,
                     R_c=p[11], C_dl=np.exp(p[12]))
    return st, so, ins


def forward(p: np.ndarray, f: np.ndarray, two_electrode=True) -> np.ndarray:
    st, so, ins = unpack(p, two_electrode)
    return measurement_vector(f, st, so, ins)


def jacobian(p: np.ndarray, f: np.ndarray, two_electrode=True, rel_step=1e-4) -> np.ndarray:
    """Numerical Jacobian d(measurement)/d(param), central differences."""
    p = np.asarray(p, dtype=float)
    y0 = forward(p, f, two_electrode)
    J = np.zeros((y0.size, p.size))
    for i in range(p.size):
        h = rel_step * max(abs(p[i]), 1e-3)
        pp, pm = p.copy(), p.copy()
        pp[i] += h
        pm[i] -= h
        J[:, i] = (forward(pp, f, two_electrode) - forward(pm, f, two_electrode)) / (2 * h)
    return J


if __name__ == "__main__":
    f = default_frequencies()
    st, so, ins = State(), Soil(), Instrument()
    eps_r, sig, sdc = complex_permittivity(f, st, so)
    Z = impedance(f, st, so, ins)
    print("phi=%.3f theta=%.3f sigma_dc=%.4f S/m" % (porosity(st.rho_d, so.rho_s), st.theta, sdc))
    for fi, e, s, z in zip(f, eps_r, sig, Z):
        print(f"{fi:10.3e} Hz  eps'={e:7.2f}  sigma_eff={s:.4f}  |Z|={abs(z):9.1f}  phase={np.degrees(np.angle(z)):7.2f}")
