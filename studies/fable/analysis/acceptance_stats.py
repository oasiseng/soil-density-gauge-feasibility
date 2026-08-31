"""
acceptance_stats.py — What gauge accuracy is needed for a useful pass/fail decision at a
"95 % of Proctor maximum dry density" specification? Plus validation-statistics helpers
(MAE, RMSE, bias, Bland-Altman limits, prediction intervals, repeatability/reproducibility)
and a sample-size calculation for the V0 experiment.

DECISION MODEL
    True relative compaction RC_true of a tested lift: modelled as a mixture reflecting practice —
    most lifts are built near or above spec, a minority fall short:
        RC_true ~ 0.80·N(97.0, 1.5²) + 0.20·N(93.5, 1.5²)   (percent of Proctor max)   [ASSUMPTION]
    Gauge reading RC_meas = RC_true + bias + N(0, s²), with s the gauge's total error SD (in % RC).
    1 pcf ≈ 0.83 % RC for a 120 pcf Proctor maximum (1/120), so s_pcf = 1.2·s_pct.

    Decision: PASS if RC_meas >= 95 (+ optional guard band g).
    False PASS rate  = P(PASS | RC_true < 95)      — the dangerous error
    False FAIL rate  = P(FAIL | RC_true >= 95)     — the costly error (rework, delay)
    We also report the "consequential" false-pass rate: P(PASS | RC_true < 93), i.e., passing a
    lift that is not marginally but materially deficient.

    Proctor uncertainty: the reference maximum density itself has multilab d2s of 2.3–3.9 pcf
    (ASTM D698 precision, FACT). It is common-mode between gauge and nuclear/sand-cone if the
    same Proctor is used, so it is excluded from the gauge-vs-reference comparison, but it is
    included in the "decision vs physical truth" variant.

SAMPLE SIZE FOR V0
    To demonstrate RMSE <= R0 against an alternative RMSE = R1 with the gauge-vs-reference
    differences approximately normal, use the chi-square distribution of the sample variance.

OUTPUT: results/acceptance_curves.csv, results/sample_size.csv and printed tables.
"""
from __future__ import annotations
import numpy as np, pandas as pd, os
from scipy import stats

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(3)
PCT_PER_PCF = 100 / 120.0  # % RC per pcf at 120 pcf Proctor max


def true_rc(n):
    m = rng.random(n) < 0.80
    return np.where(m, rng.normal(97.0, 1.5, n), rng.normal(93.5, 1.5, n))


def decision_rates(s_pcf, bias_pcf=0.0, guard_pcf=0.0, n=400_000, proctor_sd_pcf=0.0):
    rc = true_rc(n)
    s = s_pcf * PCT_PER_PCF
    b = bias_pcf * PCT_PER_PCF
    g = guard_pcf * PCT_PER_PCF
    proctor = rng.normal(0, proctor_sd_pcf * PCT_PER_PCF, n)  # common-mode error in reference
    meas = rc + b + rng.normal(0, s, n) + proctor
    passed = meas >= 95 + g
    deficient = rc < 95
    bad = rc < 93
    return dict(s_pcf=s_pcf, bias_pcf=bias_pcf, guard_pcf=guard_pcf, proctor_sd_pcf=proctor_sd_pcf,
                false_pass=passed[deficient].mean(), false_pass_material=passed[bad].mean(),
                false_fail=(~passed)[~deficient].mean(),
                overall_error=(passed != ~deficient).mean(),
                share_deficient=deficient.mean())


def curves():
    rows = []
    for s in (0.3, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0):
        for bias in (0.0, 1.0, 2.0):
            for guard in (0.0, 1.0, 2.0, 1.645):
                rows.append(decision_rates(s, bias, guard if guard != 1.645 else 1.645 * s))
                rows[-1]["guard_rule"] = "fixed" if guard != 1.645 else "1.645*s"
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "acceptance_curves.csv"), index=False)
    return df


# ---------- validation statistics helpers ----------
def validation_stats(gauge, ref):
    """Return the metrics required by the brief for paired gauge/reference data."""
    gauge, ref = np.asarray(gauge, float), np.asarray(ref, float)
    d = gauge - ref
    n = d.size
    bias = d.mean(); sd = d.std(ddof=1)
    out = dict(n=n, MAE=np.abs(d).mean(), RMSE=np.sqrt((d**2).mean()), bias=bias, sd_diff=sd,
               bias_CI95=(bias - 1.96 * sd / np.sqrt(n), bias + 1.96 * sd / np.sqrt(n)),
               BA_LoA=(bias - 1.96 * sd, bias + 1.96 * sd),
               # 95 % prediction interval half-width for a NEW single measurement
               PI95_halfwidth=stats.t.ppf(0.975, n - 1) * sd * np.sqrt(1 + 1 / n),
               R2=np.corrcoef(gauge, ref)[0, 1] ** 2,
               # proportional bias test (slope of d vs mean)
               BA_slope_p=stats.linregress((gauge + ref) / 2, d).pvalue)
    return out


def gauge_rr(readings):
    """readings: array shape (n_locations, n_operators, n_repeats) -> repeatability & reproducibility SDs
    (classic ANOVA gauge R&R without interaction term)."""
    x = np.asarray(readings, float)
    L, O, R = x.shape
    grand = x.mean()
    ss_rep = ((x - x.mean(axis=2, keepdims=True)) ** 2).sum()
    ms_rep = ss_rep / (L * O * (R - 1))
    ss_op = L * R * ((x.mean(axis=(0, 2)) - grand) ** 2).sum()
    ms_op = ss_op / (O - 1)
    var_rep = ms_rep
    var_op = max(0.0, (ms_op - ms_rep) / (L * R))
    return dict(repeatability_sd=np.sqrt(var_rep), reproducibility_sd=np.sqrt(var_op),
                GRR_sd=np.sqrt(var_rep + var_op))


def sample_size(R0, R1, alpha=0.05, power=0.90, nmax=400):
    """Smallest n such that a test of H0: RMSE >= R1 vs H1: RMSE <= R0 has the requested power.
    Uses (n-1)s²/σ² ~ chi²(n-1). Returns n and the acceptance threshold on observed RMSE."""
    for n in range(5, nmax):
        df = n - 1
        # reject H0 (RMSE >= R1) if observed s² small: s² <= R1² chi2_alpha(df)/df
        thr = R1**2 * stats.chi2.ppf(alpha, df) / df
        # power under true RMSE = R0
        pw = stats.chi2.cdf(thr * df / R0**2, df)
        if pw >= power:
            return n, np.sqrt(thr)
    return None, None


if __name__ == "__main__":
    pd.set_option("display.width", 220, "display.max_rows", 300)
    df = curves()
    print("=== Pass/fail error rates at 95 % Proctor spec (120 pcf Proctor max) ===")
    base = df[(df.bias_pcf == 0) & (df.guard_pcf == 0)]
    print(base[["s_pcf", "false_pass", "false_pass_material", "false_fail", "overall_error"]].round(3).to_string(index=False))
    print("\nWith a 1.645*s guard band (accept only if reading >= 95 % + 1.645 s → ~5 % false pass of exactly-borderline lift):")
    gb = df[(df.bias_pcf == 0) & (df.guard_rule == "1.645*s")]
    print(gb[["s_pcf", "guard_pcf", "false_pass", "false_pass_material", "false_fail"]].round(3).to_string(index=False))
    print("\nWith +1 pcf uncorrected bias (gauge reads high), no guard band:")
    print(df[(df.bias_pcf == 1.0) & (df.guard_pcf == 0)][["s_pcf", "false_pass", "false_pass_material", "false_fail"]].round(3).to_string(index=False))
    print("\nDecision vs physical truth including Proctor multilab uncertainty (sd 1.0 pcf), s=1 pcf gauge:")
    pr = pd.DataFrame([decision_rates(1.0, proctor_sd_pcf=p) for p in (0, 0.5, 1.0, 1.5)])
    pr.to_csv(os.path.join(OUT, "acceptance_proctor.csv"), index=False)
    print(pr[["proctor_sd_pcf", "false_pass", "false_fail"]].round(3).to_string(index=False))

    print("\n=== Sample size to demonstrate RMSE <= R0 (reject H0: RMSE >= R1), alpha 0.05, power 0.90 ===")
    rows = []
    for R0, R1 in ((1.0, 2.0), (1.5, 2.5), (2.0, 3.0), (2.0, 4.0), (3.0, 5.0)):
        n, thr = sample_size(R0, R1)
        rows.append(dict(R0_pcf=R0, R1_pcf=R1, n_pairs=n, accept_if_observed_RMSE_below=thr))
    ss = pd.DataFrame(rows); ss.to_csv(os.path.join(OUT, "sample_size.csv"), index=False)
    print(ss.round(2).to_string(index=False))

    print("\n=== Demo of validation_stats on synthetic data (gauge = ref + 1.0 + N(0,2.5)) ===")
    ref = rng.normal(118, 5, 40); g = ref + 1.0 + rng.normal(0, 2.5, 40)
    for k, v in validation_stats(g, ref).items():
        print(f"  {k}: {np.round(v, 3)}")
