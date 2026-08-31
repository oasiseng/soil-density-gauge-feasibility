"""Run every reproducible feasibility analysis."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    output = root / "outputs"
    for script in ("identifiability.py", "acceptance_risk.py", "uncertainty_budget.py"):
        subprocess.run([sys.executable, str(root / script), "--output", str(output)], check=True)
    print(f"All analyses completed: {output}")


if __name__ == "__main__":
    main()
