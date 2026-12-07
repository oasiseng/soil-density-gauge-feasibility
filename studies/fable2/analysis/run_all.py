"""Regenerate every number and figure quoted in studies/fable2 (about 2 minutes)."""
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
for script in ("tube_mc.py", "pycnometer_budget.py", "gamma_counting.py", "make_figures.py"):
    print(f"\n=== {script} ===", flush=True)
    subprocess.run([sys.executable, os.path.join(here, script)], check=True)
