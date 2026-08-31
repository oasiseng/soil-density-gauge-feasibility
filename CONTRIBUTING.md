# Contributing

This is an archived negative result that is meant to be continued, corrected, or refuted. Useful contributions, roughly in order of value:

1. **Experimental data.** Run any part of the merged V0 experiment (`OPEN_QUESTIONS.md` §1) and add results under `data/` per `data/README.md`. Fill in the gate table in an "Experiment result" issue. A partial campaign (one soil, one channel) is fine if it is labelled as such.
2. **Refutation of a modelling assumption.** Both forward models (`studies/fable/analysis/soil_models.py`, `studies/sol/analysis/soil_models.py`) list their ASSUMPTION parameters in their docstrings. If you have measured data or a primary source showing one is wrong, open an issue or a PR that changes the parameter and re-runs `run_all.py`; the docs quote numbers from `results/`/`outputs/` so any change should be traced through.
3. **Closing an UNKNOWN.** `OPEN_QUESTIONS.md` §2 lists them (patent claim texts, D7830-25 clauses, missing papers, market numbers). A PR that adds a sourced finding to the relevant study's research memo and flips a label from UNKNOWN to FACT is valuable.
4. **A third independent study.** If you attack the brief in `brief/ORIGINAL_BRIEF.md` yourself (human or AI-assisted), add it as `studies/<codename>/` with the same FACT/INFERENCE/ASSUMPTION/UNKNOWN discipline and add a column to `SYNTHESIS.md`.

Ground rules that both studies followed and that PRs should keep:
- Label every claim FACT (with a URL or standard clause), INFERENCE, ASSUMPTION or UNKNOWN.
- Never call anything "ASTM approved."
- Nothing in the patent material is a legal opinion; write for counsel, not as counsel.
- Do not edit the two archived studies' conclusions in place. Correct errors with a dated note and a link to the fix; add new work as new files or new studies.
- Regenerate results from code; do not hand-edit CSVs.

## Running the code

```
cd studies/fable/analysis && pip install -r requirements.txt && python run_all.py --skip-mc
cd studies/sol/analysis   && pip install -r requirements.txt && python run_all.py && python -m unittest -v test_analysis.py
```
Both are pure Python 3 (numpy/scipy/pandas/matplotlib; Sol also uses tabulate) and run in about a minute each.
