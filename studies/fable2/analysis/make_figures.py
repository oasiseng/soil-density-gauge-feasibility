"""Figures for studies/fable2. Run after tube_mc.py."""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figures")
os.makedirs(FIG, exist_ok=True)
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE = "#257de0", "#f47230"
SOIL, SOIL_D, STEEL = "#c9b79c", "#8a7557", "#5b6770"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
                     "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED})


def tube(ax, x, y0, h_tube, fill, color, label=None, w=1.0):
    ax.add_patch(Rectangle((x, y0), w, fill, fc=color, ec="none"))
    for xx in (x - 0.06, x + w):
        ax.add_patch(Rectangle((xx, y0), 0.06, h_tube, fc=STEEL, ec="none"))
    if label:
        ax.text(x + w / 2, y0 - 0.28, label, ha="center", va="top", fontsize=9, color=MUTED)


def dim(ax, x, y0, y1, text):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<->", mutation_scale=9, color=INK, lw=1))
    ax.text(x + 0.08, (y0 + y1) / 2, text, va="center", ha="left", fontsize=11, fontweight="bold")


def schematic():
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.05, 1.5, 1.25]})
    # panel 1: in place
    ax = axes[0]
    ax.add_patch(Rectangle((-0.6, 0), 2.6, 2.0, fc=SOIL, ec="none"))
    ax.add_patch(Rectangle((-0.6, -0.5), 2.6, 0.5, fc="#b3a183", ec="none"))
    tube(ax, 0.2, 0.25, 2.1, 0, SOIL)
    dim(ax, 1.42, 0.25, 2.0, "H")
    ax.text(0.7, 2.75, "1  Drive the tube.\nRead the in-place\ncolumn length H.", ha="center", va="bottom", fontsize=10)
    ax.text(0.7, -0.62, "compacted lift", ha="center", va="top", fontsize=9, color=MUTED)
    ax.set_xlim(-0.7, 2.3); ax.set_ylim(-1.0, 3.9)
    # panel 2: recompact at several waters
    ax = axes[1]
    hs = [1.72, 1.62, 1.66]
    labs = ["as found", "+ water", "+ more"]
    for i, (h, lab) in enumerate(zip(hs, labs)):
        x = i * 1.55
        tube(ax, x, 0, 2.1, h, SOIL_D, lab)
        ax.plot([x, x + 1.0], [1.75, 1.75], ls=(0, (3, 3)), color=MUTED, lw=1)
    dim(ax, 1.55 + 1.12, 0, hs[1], "h")
    ax.text(3.1 + 1.1, 1.75, "H", va="center", ha="left", fontsize=10, color=MUTED)
    ax.text(2.05, 2.75, "2  Recompact the same soil in the same tube\nwith the reference hammer blows, at a few\nwater contents. Read the height h each time.",
            ha="center", va="bottom", fontsize=10)
    ax.set_xlim(-0.3, 4.7); ax.set_ylim(-1.0, 3.9)
    # panel 3: curve
    ax = axes[2]
    x = np.array([0, 1.5, 3.0]); y = np.array([98.3, 92.6, 94.9])
    c = np.polyfit(x, y, 2); xx = np.linspace(-0.3, 3.3, 100)
    ax.plot(xx, np.polyval(c, xx), color=BLUE, lw=2)
    ax.scatter(x, y, s=60, color=BLUE, edgecolor="white", linewidth=2, zorder=3)
    xm = -c[1] / (2 * c[0]); ym = np.polyval(c, xm)
    ax.axhline(100, color=MUTED, lw=1, ls=(0, (3, 3)))
    ax.text(3.3, 100.4, "H (in place)", ha="right", va="bottom", fontsize=9, color=MUTED)
    ax.annotate("lowest point = Proctor maximum", (xm, ym), (1.65, 89.3), ha="center", fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=1))
    ax.set_ylim(88, 102); ax.set_xlim(-0.4, 3.4)
    ax.set_xlabel("water added (spoonfuls)"); ax.set_ylabel("h as % of H")
    ax.set_xticks([0, 1.5, 3.0]); ax.set_xticklabels(["0", "1", "2"])
    ax.grid(axis="y", color=GRID, lw=1); ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title("3  Relative compaction = lowest h ÷ H\n(here 92.5 %: fails a 95 % spec)", fontsize=10, loc="center")
    for a in axes[:2]:
        a.set_aspect("equal"); a.axis("off")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig1_tube_test.png"), dpi=170, facecolor="white")
    plt.close(fig)


def decisions():
    d = pd.read_csv(os.path.join(HERE, "results", "decision_rates.csv"))
    d = d[d.guard_pctRC == 0]
    rows = [("One tube test (central)", d[(d.method == "tube x1") & (d.scenario == "central") & (d.soil == "CL")]),
            ("Three tube tests averaged (central)", d[(d.method == "tube x3") & (d.scenario == "central") & (d.soil == "CL")]),
            ("Three tube tests (pessimistic)", d[(d.method == "tube x3") & (d.scenario == "pessimistic") & (d.soil == "CL")]),
            ("Three tube tests, hammer energy 15 % low", d[(d.method == "tube x3") & (d.scenario == "lazy_hammer") & (d.soil == "CL")]),
            ("Gauge + lab Proctor (best case)", d[d.method == "gauge + lab Proctor (best case)"]),
            ("Gauge + lab Proctor (typical)", d[d.method == "gauge + lab Proctor (typical)"]),
            ("Gauge + mismatched Proctor", d[d.method == "gauge + mismatched Proctor"])]
    labels = [r[0] for r in rows]
    fp = [100 * float(r[1].false_pass.iloc[0]) for r in rows]
    ff = [100 * float(r[1].false_fail.iloc[0]) for r in rows]
    y = np.arange(len(rows))[::-1]
    fig, ax = plt.subplots(figsize=(8.6, 5.0))
    ax.barh(y + 0.19, fp, height=0.34, color=ORANGE, label="Deficient lift passed (true RC < 95 %)")
    ax.barh(y - 0.19, ff, height=0.34, color=BLUE, label="Adequate lift failed (true RC ≥ 95 %)")
    for yy, a, b in zip(y, fp, ff):
        ax.text(a + 0.5, yy + 0.19, f"{a:.0f} %", va="center", fontsize=9, color=INK)
        ax.text(b + 0.5, yy - 0.19, f"{b:.0f} %", va="center", fontsize=9, color=INK)
    ax.set_yticks(y); ax.set_yticklabels(labels)
    ax.set_xlabel("share of lifts in that class given the wrong decision (simulated, no guard band)")
    ax.set_xlim(0, 36)
    ax.grid(axis="x", color=GRID, lw=1); ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(-0.02, 1.0), ncol=2, fontsize=9,
              handlelength=1.2, columnspacing=1.5)
    fig.suptitle("Simulated pass/fail errors at a 95 % specification (lean clay)", fontsize=11, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(os.path.join(FIG, "fig2_decision_errors.png"), dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    schematic(); decisions()
    print("figures written to", FIG)
