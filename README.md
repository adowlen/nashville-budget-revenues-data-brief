# Nashville Budget Revenues - Budget vs Actual, FY2010-FY2025 (Machine Readable brief, 2026-11-29)

Analysis of Metro Nashville's budget-to-actual revenue view (985 revenue lines, pulled 2026-11-29): how far actual revenues land from budgeted, by year, fund, department, and object account, which lines miss most consistently, and the BEP/TISA rename inside FY2024. All amounts are computed on absolute magnitudes; the source records revenues predominantly as negative numbers (see stats.json sign_convention).

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis) and challenge list
- charts/ - four data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - pull_data.py, years.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - revenues_raw.csv (985 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests, pandas (plus standard library json, time)
- audit.py: pandas, numpy (plus standard library json, collections)
- build_stats.py: pandas, numpy (plus standard library json)
- charts.py: matplotlib (plus standard library json)
- verify_independent.py: standard library only (csv, json, collections), plus the package's own years.py column map
- hero_composite.py: Pillow (plus standard library glob)
- years.py: no imports (shared fiscal-year column map)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville's revenue ledger" (2026-11-29), https://github.com/adowlen/nashville-budget-revenues-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
