"""run_all.py — Reproduce every number quoted in the /docs from scratch.
Runtime: ~1 min for identifiability/calibration/acceptance/degeneracy (30 s), plus ~4 min for the
electronics Monte Carlo at n_mc=60 (results shipped in results/ were generated with n_mc=150).
Usage:  python run_all.py [--skip-mc]
"""
import subprocess, sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
steps = ["soil_models.py", "identifiability.py", "calibration_transfer.py", "degeneracy_search.py",
         "acceptance_stats.py"]
if "--skip-mc" not in sys.argv:
    steps.append("electronics_mc.py")
steps.append("make_figures.py")
for s in steps:
    t = time.time()
    print(f"\n{'='*30} {s} {'='*30}")
    subprocess.run([sys.executable, os.path.join(HERE, s)], check=True)
    print(f"[{s} done in {time.time()-t:.0f} s]")
