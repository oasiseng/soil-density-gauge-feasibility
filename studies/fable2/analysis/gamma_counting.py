"""Counting statistics for direct-transmission gamma densitometry at low source activity.
Purpose: show that the one non-destructive physics that works is limited by regulation and
cost, not by signal. Narrow-beam (unscattered) counts only, so this is a floor on performance:
real gauges also count scattered photons.
FACT: Cs-137 662 keV, 0.851 photons/decay, mass attenuation in soil ~0.0775 cm2/g.
ASSUMPTION: 25 cm source-detector path of which 20 cm is soil; scintillator face and intrinsic
peak efficiency as listed.
"""
import os
import numpy as np
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
MU_M = 0.0775      # cm2/g
RHO = 2.0          # g/cm3 wet density
X = 20.0           # cm of soil in the path
R = 25.0           # cm source-detector distance

rows = []
for act_uci in (10, 90, 8000):
    for det, area, eff in (("25 mm CsI(Tl)+SiPM", 4.9, 0.25), ("50 mm NaI/CsI", 19.6, 0.35)):
        gps = act_uci * 3.7e4 * 0.851
        rate = gps * area / (4 * np.pi * R ** 2) * eff * np.exp(-MU_M * RHO * X)
        for t in (60, 240):
            n = rate * t
            # dN/N = -mu_m * x * d(rho)  ->  sd(rho) = 1 / (mu_m x sqrt(N))
            sd_rho = 1 / (MU_M * X * np.sqrt(n))
            rows.append(dict(activity_uCi=act_uci, detector=det, count_s=t, peak_cps=rate,
                             sd_wet_density_pcf=62.43 * sd_rho))
df = pd.DataFrame(rows)
df.to_csv(os.path.join(OUT, "gamma_counting.csv"), index=False)
if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print(df.round(2).to_string(index=False))
