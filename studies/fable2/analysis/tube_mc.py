"""Monte Carlo of the constant-dry-mass "tube test" for relative compaction (RC).

Method being simulated (see ../README.md):
  1. A thin-wall tube is driven into the lift. In-place length of the sampled soil column, H,
     is read with a depth gauge (penetration P and core length L; H = max(L, P)).
  2. The SAME soil is recompacted in the SAME tube at reference (Proctor) energy and its
     compacted height h is read. This is repeated at a few water contents (add or dry).
  3. RC = h_min / H.  Dry mass is constant, cross-section is constant, so the density ratio is a
     length ratio. No scale, no oven, no Proctor from a lab, no soil-specific calibration.

Everything below marked ASSUMPTION is a guess to be replaced by the V0 bench data.
FACT anchors used to choose magnitudes are cited in ../README.md.
"""
import os
import numpy as np
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
os.makedirs(OUT, exist_ok=True)
H0_MM = 116.4          # FACT: 4-in Proctor mold height 4.584 in
PCF_PER_PCT = 1.20     # 1 % RC = 1.2 pcf at a 120 pcf maximum (same convention as studies/fable)

# Lab compaction curves: rho_lab(w)/rho_max = 1 - a*(w-w_opt)^2, different a each side. ASSUMPTION.
SOILS = {
    #        w_opt  a_dry    a_wet   field moisture offset range (pts)  reuse gain per cycle
    "CL": dict(wo=16.0, ad=0.0045, aw=0.0075, off=(-4.0, 2.0), reuse=0.0015),
    "SM": dict(wo=11.0, ad=0.0030, aw=0.0060, off=(-4.0, 2.0), reuse=0.0008),
    "SP": dict(wo=12.0, ad=0.0006, aw=0.0020, off=(-7.0, 2.0), reuse=0.0),
}

# Error scenarios (1-sigma, fractions unless noted). ASSUMPTION, bracketing FACT anchors.
SCENARIOS = {
    #                  sampling bias/sd     compaction rep.  energy (operator)  gauge mm  seat bias mm
    "optimistic":  dict(sb=0.000, ss=0.005, sc=0.004, sE=0.002, gr=0.2, seat=0.1),
    "central":     dict(sb=-0.003, ss=0.010, sc=0.006, sE=0.003, gr=0.3, seat=0.2),
    "pessimistic": dict(sb=-0.010, ss=0.015, sc=0.008, sE=0.006, gr=0.5, seat=0.4),
    # the failure the method cannot see: operator under-delivers 15 % of the blow energy
    "lazy_hammer": dict(sb=-0.003, ss=0.010, sc=0.006, sE=0.003, gr=0.3, seat=0.2, e_shift=-0.15),
}
DENS_PER_LN_E = 0.04   # ASSUMPTION: d(ln rho_max)/d(ln E); std->mod Proctor (4.5x energy) ~ +6 % density
STEP_PT = 1.5          # nominal water step, points of water content (a measured spoonful per kg)
STEP_SD = 0.4          # actual step scatter (spray loss, evaporation, mixing)
MAX_COMPACTIONS = 5
LOSS_PER_CYCLE = 0.001  # ASSUMPTION: up to 0.1 % of solids lost per handling cycle (conservative direction)


def lab_ratio(w, s):
    d = w - s["wo"]
    return np.where(d < 0, 1 - s["ad"] * d * d, 1 - s["aw"] * d * d)


def one_test(rc_true, soil, sc, rng, e_op=None):
    """Simulate one tube test. Returns (rc_measured_percent, n_compactions, bracketed).
    e_op: operator/hammer energy error shared by replicate tests (drawn here if None)."""
    s = SOILS[soil]
    w_f = s["wo"] + rng.uniform(*s["off"])
    e_s = rng.normal(sc["sb"], sc["ss"])                 # solids captured per unit measured length
    e_E = (rng.normal(0, sc["sE"]) if e_op is None else e_op) + DENS_PER_LN_E * np.log1p(sc.get("e_shift", 0.0))
    H_meas = H0_MM + rng.normal(0, sc["gr"])
    solids = (1 + e_s) * rc_true / 100.0 * H0_MM          # in units of mm of soil at rho_max

    def compact(w, cycle):
        nonlocal solids
        solids *= 1 - rng.uniform(0, LOSS_PER_CYCLE)
        dens = lab_ratio(w, s) * (1 + e_E) * (1 + rng.normal(0, sc["sc"])) * (1 + s["reuse"] * cycle)
        return solids / dens + abs(rng.normal(sc["seat"], sc["seat"] / 2)) + rng.normal(0, sc["gr"])

    xs, hs = [0.0], [compact(w_f, 0)]                     # x = nominal cumulative water added (pts)
    w = w_f
    # first move: add water. If height rises, soil was at/wet of optimum -> go the drying way.
    direction = +1
    w += STEP_PT + rng.normal(0, STEP_SD)
    xs.append(STEP_PT); hs.append(compact(w, 1))
    if hs[1] > hs[0]:
        direction = -1
        w = w_f
        x = 0.0
    else:
        x = STEP_PT
    bracketed = False
    while len(hs) < MAX_COMPACTIONS:
        w += direction * (STEP_PT + rng.normal(0, STEP_SD))
        x += direction * STEP_PT
        xs.append(x); hs.append(compact(w, len(hs)))
        order = np.argsort(xs)
        hh = np.array(hs)[order]
        i = int(np.argmin(hh))
        if 0 < i < len(hh) - 1:
            bracketed = True
            break
    order = np.argsort(xs)
    xx, hh = np.array(xs)[order], np.array(hs)[order]
    i = int(np.argmin(hh))
    h_min = hh[i]
    if 0 < i < len(hh) - 1:                               # parabola through the lowest three
        c = np.polyfit(xx[i - 1:i + 2], hh[i - 1:i + 2], 2)
        if c[0] > 0:
            h_min = min(h_min, np.polyval(c, -c[1] / (2 * c[0])))
    return 100.0 * h_min / H_meas, len(hs), bracketed


def error_budget(n=20000, seed=11):
    rng = np.random.default_rng(seed)
    rows = []
    for scen, sc in SCENARIOS.items():
        for soil in SOILS:
            err, ncomp, br = [], [], []
            for _ in range(n):
                rc = rng.uniform(88, 102)
                m, k, b = one_test(rc, soil, sc, rng)
                err.append(m - rc); ncomp.append(k); br.append(b)
            err = np.array(err)
            rows.append(dict(scenario=scen, soil=soil, bias_pctRC=err.mean(), sd_pctRC=err.std(),
                             rmse_pctRC=np.sqrt((err ** 2).mean()), rmse_pcf=np.sqrt((err ** 2).mean()) * PCF_PER_PCT,
                             p05=np.percentile(err, 5), p95=np.percentile(err, 95),
                             mean_compactions=np.mean(ncomp), bracketed_frac=np.mean(br)))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "tube_error_budget.csv"), index=False)
    return df


def replicate_stats(n=15000, seed=23):
    """Error of the mean of k replicate tests at one spot (operator energy error shared)."""
    rng = np.random.default_rng(seed)
    rows = []
    for scen in ("optimistic", "central", "pessimistic"):
        sc = SCENARIOS[scen]
        for soil in SOILS:
            err = np.empty((n, 3))
            for j in range(n):
                rc = rng.uniform(88, 102)
                e_op = rng.normal(0, sc["sE"])
                err[j] = [one_test(rc, soil, sc, rng, e_op)[0] - rc for _ in range(3)]
            for k in (1, 3):
                e = err[:, :k].mean(axis=1)
                rows.append(dict(scenario=scen, soil=soil, k=k, bias_pctRC=e.mean(), sd_pctRC=e.std(),
                                 rmse_pctRC=np.sqrt((e ** 2).mean())))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "replicate_stats.csv"), index=False)
    return df


def true_rc(n, rng):
    """Same population as studies/fable/analysis/acceptance_stats.py: 80 % good lifts, 20 % deficient."""
    m = rng.random(n) < 0.80
    return np.where(m, rng.normal(97.0, 1.5, n), rng.normal(93.5, 1.5, n))


def decisions(n=60000, seed=5):
    """Pass/fail rates at a 95 % criterion for k replicate tube tests at one location vs. a
    conventional single gauge test referenced to a separate lab Proctor."""
    rng = np.random.default_rng(seed)
    rows = []
    rc = true_rc(n, rng)
    deficient, bad, good = rc < 95, rc < 93, rc >= 96
    for scen in ("optimistic", "central", "pessimistic", "lazy_hammer"):
        sc = SCENARIOS[scen]
        for soil in ("CL", "SP"):
            meas = np.empty((n // 3, 3))
            for j, r in enumerate(rc[:n // 3]):
                e_op = rng.normal(0, sc["sE"])           # same operator and hammer for the replicates
                meas[j] = [one_test(r, soil, sc, rng, e_op)[0] for _ in range(3)]
            r3 = rc[:n // 3]
            d3, b3, g3 = r3 < 95, r3 < 93, r3 >= 96
            for k in (1, 3):
                m = meas[:, :k].mean(axis=1)
                for guard in (0.0, 1.0):
                    p = m >= 95 + guard
                    rows.append(dict(method=f"tube x{k}", scenario=scen, soil=soil, guard_pctRC=guard,
                                     false_pass=p[d3].mean(), false_pass_material=p[b3].mean(),
                                     false_fail=(~p)[~d3].mean(), false_fail_good=(~p)[g3].mean()))
    # conventional comparator. FACT anchors: gauge repeatability 0.26-0.46 pcf (D6938); Proctor
    # multi-lab SD 0.6-1.4 pcf (D698); ASSUMPTION: Proctor sample/soil mismatch 0-1.5 pcf, gauge
    # moisture error 0.5 pt -> ~0.5 pcf.
    for label, gauge, proctor in (("gauge + lab Proctor (best case)", 0.6, 0.8),
                                  ("gauge + lab Proctor (typical)", 0.8, 1.4),
                                  ("gauge + mismatched Proctor", 0.8, 2.5)):
        for guard in (0.0, 1.0):
            m = rc + rng.normal(0, gauge / PCF_PER_PCT, n) + rng.normal(0, proctor / PCF_PER_PCT, n)
            p = m >= 95 + guard
            rows.append(dict(method=label, scenario="-", soil="-", guard_pctRC=guard,
                             false_pass=p[deficient].mean(), false_pass_material=p[bad].mean(),
                             false_fail=(~p)[~deficient].mean(), false_fail_good=(~p)[good].mean()))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "decision_rates.csv"), index=False)
    return df


if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print(error_budget().round(2).to_string(index=False))
    print(replicate_stats().round(2).to_string(index=False))
    print(decisions().round(3).to_string(index=False))
