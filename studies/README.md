# studies/ — three answers to the same brief

Both were produced on 2026-08-31 from `../brief/ORIGINAL_BRIEF.md` by separate AI-assisted research sessions (codenames Fable and Sol), each with its own web research, patent search, forward model and code, neither seeing the other. They are preserved as delivered, minus Python caches and copyrighted source PDFs (Sol's `tmp/pdfs`, replaced by the URLs in its `docs/SOURCE_REGISTER.md`).

| | fable/ | sol/ |
|---|---|---|
| Verdict | D — KILL (as specified) | B — BUILD THE EXPERIMENT ONLY |
| Entry point | `README.md` → `docs/EXECUTIVE_VERDICT.md` | `README.md` → `docs/EXECUTIVE_VERDICT.md` |
| Docs | 12 (adds COMPETITOR_TEARDOWN) | 13 (adds SOURCE_REGISTER) |
| Analysis | Fisher-information CRB by calibration regime; degeneracy optimizer; Purdue-style calibration transfer under drift; electronics/contact Monte Carlo; pass/fail decision curves; sample size | Synthetic EM/thermal/impact forward model; pooled vs leave-one-soil-out vs project-specific; nearest-neighbour degeneracy; Jacobian condition; direct and thermal uncertainty budgets; acceptance risk and three-way decision zones; unit tests |
| Research memos | `research/R1–R4` (ASTM, market, patents with verbatim claims, physics literature) | `docs/SOURCE_REGISTER.md` |
| Distinctive contributions | Loss-tangent argument (permittivity invisible < 30–100 MHz → AD5940 insufficient); temperature as largest instrument lever (±1 °C ≈ 3 pcf); 2E vs 4E floor; relative-compaction pivot; verbatim '796 claim 1 | Heat-pulse heat-capacity channel and its budget; instrumented impact channel; D8153 framing; optical hole-volume and GPR patent families; PASS/FAIL/INCONCLUSIVE logic; 81-specimen sequential design with interim stop gate |

**Added 2026-12-07: `fable2/`.** A third AI-assisted study that relaxes the brief's "electrical, non-destructive" constraint and asks only for a cheap, defensible 95 %-of-Proctor decision. Verdict **C — PIVOT**: measure relative compaction directly as a length ratio in a drive tube that doubles as the compaction mold (constant-dry-mass method, Ontario 1968 / Vermont 1981, combined with Hilf/ASTM D5080 water bracketing). Modelled, not measured; a ≈ $150 bench test with pre-registered gates is in `fable2/README.md` §9. Single-file write-up plus `analysis/` (Monte Carlo of the tube test, decision rates vs gauge + lab Proctor, air-pycnometer and low-activity gamma budgets).

Read `../SYNTHESIS.md` for the reconciliation. Known errata for either study should be filed as issues, not edited in place.
