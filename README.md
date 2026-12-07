# Can a $999 non-nuclear soil density gauge exist? A documented negative result

**Status: archived negative result, open for continuation.** Two independent feasibility studies (August 2026) attacked the same idea — a sub-$1,500 electrical/electromagnetic gauge that reads dry density and moisture of compacted soil well enough for construction acceptance testing. Neither found a path to the product as specified. Both found the *same* reason, by different routes, and both left behind reproducible code, a pre-registered ~$500–750 experiment that nobody has run, and three pivots that use what electrical measurement is actually good at.

This repository exists so the next person who has this idea can start from the end of our work instead of the beginning of theirs.

## The idea

Replace the nuclear density gauge (Troxler/Humboldt/InstroTek, $8–14k, NRC licence, radiation safety officer, leak tests, hazmat shipping) with a licence-free electrical instrument at $999 that a technician can carry to a lift, press or push into the soil, and get dry density and water content good enough to decide pass/fail against "95 % of Proctor maximum."

## Why it does not work (the short version)

1. **Density is the weakest lever on every electrical observable.** A +3 pcf density change moves the soil's impedance by about 3 %. A +1 °C change in soil temperature moves it 2 %. A 20 % change in pore-water salinity moves it 1.2 %. Five more points of fines move it 29 %. The permittivity signature of density is ~17× weaker than that of water and can even change sign in high-surface-area clays.
2. **The confounders cannot be measured in situ, so density is only identifiable *conditional on* soil-specific calibration.** A soil 3–5 pcf denser can be made spectrally indistinguishable (within realistic electronics noise, across a 20-point 1 kHz–100 MHz sweep) from the reference soil by changes a project calibration cannot pin: pore water 20 % less conductive, solid-grain permittivity −0.15, bulk temperature +1 °C. A frequency sweep does not add a density axis — it identifies soil *type*.
3. **A useful pass/fail decision at 95 % Proctor needs ≤ 1–1.5 pcf total error (both studies: ~0.7–1.5 pcf).** With perfect calibration transfer an electrical two-observable method reaches 1.5–2 pcf; under ordinary field drift (rain, a new water truck, ±3 % fines, ±10 °C) it degrades to 3–16 pcf. At the 3 pcf that calibrated commercial devices actually achieve, a gauge passes ~29 % of deficient lifts, or — guard-banded to be safe — fails ~75 % of good ones.
4. **The calibration that fixes it requires the instrument being replaced.** Multiple companion nuclear or sand-cone tests per soil per condition — which is what the Humboldt EDG required and what 41 surveyed DOTs called "time-consuming" and did not adopt. No US state accepts any non-nuclear density gauge for soils. Chinese EDG clones at $2–4k already exist and did not change this. Price was never the barrier.
5. **The 20-year field record is the model's prediction, already run:** EDG/SDG/MDI across a dozen DOTs and the Army Corps — uncorrected R² 0.17–0.24, calibrated 2.7–10 pcf, "banding," 39.8 % pass/fail agreement (Nebraska).

Electronics are *not* the bottleneck (with every soil constant known, electronics noise alone would permit 0.2–0.4 pcf on sands). Hardware cost is *not* the bottleneck (fully loaded COGS $270–380 at 1,000/yr is achievable). IP is resolvable but not free (one broad active patent, EDG LLC US 11,041,796, reads on every architecture that works and looks anticipated by its own assignee's expired patent).

## Where the two studies disagree

| | `studies/fable` | `studies/sol` |
|---|---|---|
| Verdict | **D — KILL** (as specified) | **B — BUILD THE EXPERIMENT ONLY** |
| EM-only universal density | rejected | rejected |
| EM-only with project calibration, under field drift | 3–8 pcf (empirical), 6–18 pcf (physics inversion) | 6.5 pcf (synthetic project-specific) |
| Required total error for useful pass/fail | ≤ 1–1.5 pcf | ~0.73 pcf (5 % false pass at true 94 %) |
| Best surviving pivot | Fixed-electrode *relative* compaction meter; electrical moisture + mechanical density; modulus + moisture | Direct mass–volume–moisture; EM + impact performance screen |
| What justifies spending money | Nothing for the product; a ~$750 kill-confirmation experiment if founders need to see it | A ~$470 multi-physics experiment: does a **heat-pulse** channel (volumetric heat capacity carries a solid-mass term) or an **instrumented impact** channel add enough independent information? |

The disagreement is narrow and honest: Sol identified two physically independent channels EM lacks; Fable's position is that Sol's own uncertainty budget for the thermal channel (6.5 pcf, dominated by solid heat-capacity uncertainty) and the documented weakness of stiffness-density correlations make the hybrid unlikely to close a 4× gap. `SYNTHESIS.md` reconciles the two in detail. **Both agree that the hybrid experiment is the only thing worth paying for, and that no enclosure, app, PCB or marketing should precede it.**

## What is in here

```
README.md                  ← this file
SYNTHESIS.md               ← where the two studies agree, disagree, and why; consolidated numbers
OPEN_QUESTIONS.md          ← the experiment nobody has run, merged from both protocols; what would change the verdict
CONTRIBUTING.md            ← how to add experimental data, fix a model, or extend the patent map
brief/ORIGINAL_BRIEF.md    ← the prompt both studies answered
data/                      ← schema + empty tables for V0 experiment results (bring your own soil)
studies/
  fable/                   ← study 1: 12 docs, Python analysis (Fisher-information identifiability, degeneracy search,
                             calibration-transfer, electronics Monte Carlo, pass/fail statistics), 4 sourced research memos
  sol/                     ← study 2: 13 docs, Python analysis (synthetic EM/thermal/impact forward model, leave-one-soil-out,
                             degeneracy, uncertainty budgets, acceptance risk), unit tests, source register
  fable2/                  ← study 3 (2026-12-07): verdict C — measure relative compaction as a length ratio in a drive tube
                             that doubles as the Proctor mold; Monte Carlo, decision rates, bench-test gates
```

Each study is preserved as delivered (only caches and copyrighted source PDFs removed). They were produced independently from the same brief on the same day by two different AI-assisted sessions, each doing its own literature, patent and market research, then reviewed and corrected against their own outputs. Read them as two expert opinions, not as ground truth; every claim is labelled FACT (sourced), INFERENCE, ASSUMPTION or UNKNOWN.

## Reproduce the numbers

```bash
# Study 1 (~1 min, or ~5 min with the electronics Monte Carlo)
cd studies/fable/analysis && pip install -r requirements.txt && python run_all.py --skip-mc

# Study 2 (~1 min)
cd studies/sol/analysis && pip install -r requirements.txt && python run_all.py && python -m unittest -v test_analysis.py
```

## If you want to continue this

Read `OPEN_QUESTIONS.md`. The cheapest decisive next step is a 3-soil, ~46–81-specimen mold experiment with an AD5940 evaluation board, a NanoVNA, a dual-needle heat-pulse fixture, thermistors and a drive-cylinder/oven ground truth. Pre-registered kill thresholds are written down. If you run it, please add your data under `data/` following the schema, whatever the result — a second negative result is as valuable as a positive one.

**Update 2026-12-07.** A third study, `studies/fable2`, proposes a non-electrical route that needs no soil calibration: a drive tube reused as the compaction mold, so relative compaction is the ratio of two lengths. It is modelled, not measured; its ≈ $150 bench test is the cheapest experiment in the repository. See `SYNTHESIS.md` §5.

## What this is not

Not a legal opinion (patent sections are engineering landscapes for counsel). Not a validated soil model (the forward models are syntheses of published relationships with stated assumptions; they reproduce published calibration constants and best-case accuracies, which is corroboration, not validation). Not a statement about any specific commercial product's performance beyond what the cited public evaluations report. Not "ASTM approved" anything — ASTM does not approve products.

## Licence

Code (`studies/*/analysis`) under MIT; documents under CC BY 4.0. See `LICENSE` and `LICENSE-docs`. If you use this work, a citation (see `CITATION.cff`) or a link back is appreciated.
