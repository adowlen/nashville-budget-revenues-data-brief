# Verification - Nashville Budget to Actual Revenues brief, 2026-11-29

Python environment: system python3 (pandas 2.1.4, numpy, requests, matplotlib, Pillow verified importing together in one interpreter at run start).

## Thesis (story gate 13.1, recorded BEFORE analysis, in reviewer-notes.md)
Across FY2010-FY2025, Nashville's actual revenues land close to budget in total in most years, but that aggregate closeness is carried by a small number of large lines, while a persistent set of fund, department, and object-account lines misses budget in the same direction year after year, and the largest misses in the most recent completed years are concentrated in a few funds and accounts. The analysis supports the thesis with one refinement: the aggregate closeness is an offsetting pattern across many lines (median line-level miss 23.29%; 48.35% of comparable line-years more than 25% off), not only a few large lines; the brief states the offsetting mechanism as measured.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose. (The audit script was amended once and re-run, still before charts and prose, to condition the sign shares on nonzero cells after the first run showed zeros dominate the cell counts; both runs pass and the final output is the one recorded.)

- Sign convention / polarity check (the critical check for this dataset): revenues are recorded predominantly as NEGATIVE numbers. Of nonzero cells, budgeted is negative in 99.84% (n=6,337) and actual in 95.14% (n=7,832). There are NO nulls in any year column; a zero encodes no recorded figure (9,423 of 15,760 budgeted cells and 7,928 of 15,760 actual cells are zero). DECISION, printed in the brief and stats.json: all variances use absolute magnitudes, variance = actual_mag - budgeted_mag, variance_pct = 100 * variance / budgeted_mag. Matched-vs-excluded sample for the sign rule: audit prints the first 3 raw rows (all negative pairs, e.g. GSD General / Administrative / Real Prop-current FY2025 budgeted -608,394,400, actual -590,062,095.74) and the FY2024 minority-sign sample (25 rows with any positive raw value, all prior-year/trustee or gain/loss lines with zero recorded budget). abs() is sign-symmetric, so no row is dropped for its sign.
- Zero/null sentinel handling: a line-year is comparable only when budgeted is recorded, |budgeted| > 0, and actual is recorded. Per-year comparable counts run 356-519 of 985 lines (full table in data/audit_output.txt). "Unknown" (no recorded budget) line-years are excluded from every variance numerator AND denominator and counted; actual recorded on no-budget lines is totaled separately per year in stats.json (FY2024 $428,898,002; FY2025 $167,817,527).
- Numerator/denominator unit agreement: every variance_pct is dollars over dollars for the same line-year or the same stated aggregate population; asserted in audit and reproduced by the independent verifier.
- Categorical exhaustiveness: audit records Counters for Fund (6), Fund_Description (6), Department (42), Department_Description (42), Business_Unit (267), Business_Unit_Description (267), Object_Account (360), Object_Account_Description (358). Code-to-description mapping is one-to-one for every code (0 codes with more than one description on all four pairs). All 985 rows carry distinct Fund/Department/Business_Unit/Object_Account keys; duplicate key rows = 0.
- Year-column pairing: the service's field names are inconsistent (FY_14_*, FY18_Budgeted_Revenues with FY_18_Actual_Revenues, FY2020_*); the pairing in code/years.py is asserted against the pulled columns in the audit.

## Join hygiene (Section 10.2)
- No external join is performed; all groupings are internal to the single view.
- Physical scale: 985 revenue lines, 16 fiscal years, $35,783,548,802 budgeted and $36,006,017,724 actual on the 6,337 comparable line-years - printed alongside the shares in the brief.
- Built-in internal control group: the independent verifier's fund-group sums reproduce the overall comparable totals exactly for both the recent window and all years (control_fund_sum_recent, control_fund_sum_all in data/verify_independent_output.json), i.e. the parts sum to the whole under an independent implementation. A second internal control is the BEP/TISA pair: two lines whose FY2024 records are mirror images of a rename (budget with $0 actual; $286,521,714 actual with no budget) combine to +2.33%, the size of variance the pair's own FY2023 (-1.58%) and FY2025 (-0.81%) records show.

## Methods checklist (Section 3)
- Base rates and exposure: variances are dollar-weighted population totals over the comparable population, not samples; no external exposure denominator exists or is implied. Line-level percentages always carry their line-year counts.
- Direction of causality: no causal claim is made; persistence is described, and the "What this might mean" section carries the strongest alternative explanation (budgeted-column assembly) alongside the reading.
- Category and definition changes over the window: checked. Code/description mappings are stable and one-to-one across the file; the one visible category change is the BEP/TISA rename in FY2024, documented from the rows themselves and given its own brief section with both as-recorded and pair-combined figures. Whether the budgeted column is adopted, amended, or final is NOT stated in the view - flagged prominently in the brief and Methods; INCOMPLETE CHECK (cannot be completed from this dataset).
- Exact date range: fiscal years 2010-2025, stated in the brief, stats.json, and Methods.
- Joins: none. Match-rate item not applicable; internal classification covers all 985 lines.
- Small counts: percentages on groups built from fewer than 30 comparable line-years are flagged at the point of use (MNPS Debt Service 28, USD Debt Service 24, Sheriff 16, Codes Administration 25, and all object-account groups, whose counts are printed with every percentage). No group under 30 cases carries an unflagged percentage claim.
- Official definitions: fund, department, and account labels are the view's own descriptions; "budgeted" and "actual" are the view's own column labels, with the adopted/amended limit stated.
- Recording artifacts (found by the audit/build, printed in the brief): FY2010 actual matches budget within 0.01% on 467 of 519 comparable lines (89.98%), vs 3.00-5.71% in every other year - FY2010 is printed for completeness and no finding rests on it.

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation, standard library; shares only the years.py column map). Output: data/verify_independent_output.json. PASS: all 54 checks pass - rows 985; per-year budgeted and actual totals and comparable counts for all 16 years; fund-table reproduction for recent and all years; fund-sum internal controls; nonzero-cell sign check.

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests/pandas for pull; pandas/numpy for audit and build; matplotlib for charts; Pillow for hero composite; standard library only for the verifier, plus years.py).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived figures (-79,011,227 / 3,270,109,600 = -2.42%; -73,484,729 / 3,293,193,500 = -2.23%; 467 / 519 = 89.98%; pair FY2024 +6,521,714 / 280,000,000 = +2.33%).

## Story gate (Section 13)
- Thesis: above, recorded before analysis.
- Cold reader: COMPLETED 2026-11-29 (fresh reader, brief text only). Verbatim return:
  1. Point: "Nashville Metro's revenue totals look close to budget over 16 years only because individual lines consistently miss in opposite directions and cancel out, with FY2025 coming in $79 million short and FY2024's huge apparent shortfall mostly explained by one renamed state education funding line."
  2. Most memorable number: "-$79,011,227 — the FY2025 variance, about -$216,469 per day."
  3. Bored/lost: "'The sixteen years' — the long year-by-year list of budgeted/actual totals from FY2010 through FY2025 blurred together before the FY2010 recording note and the offsetting-lines point brought the focus back."
  Story gate PASS: the returned point matches the recorded thesis in substance (aggregate closeness produced by offsetting, persistent line-level misses; FY2025 and the FY2024 rename as the recent-year story), and the memorable number is the headline finding. The bored point (the year-by-year list) is recorded; the list is the auditable year table the brief's standards require, and no figure was changed.
- Human-scale conversion: headline carries one, labeled derived - the FY2025 variance of -$79,011,227 is about -$216,469 per day of the fiscal year (stats.json human_scale_derived).

## Hero check
hero.png was viewed after compositing: generated illustration (Nashville skyline over an open ledger with teal and amber columns, charcoal/amber/teal palette), headline composited over a gradient scrim in the clean top field, fully legible, no clipping. PASS. Source art in hero_source/.

## Privacy check
The brief names only aggregate figures and Metro's own fund, department, and account labels from a public budget dataset. No individual or personal data appears anywhere in the package.
