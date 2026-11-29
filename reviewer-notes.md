# Reviewer notes - Nashville Metro Budget to Actual Revenues, 2026-11-29

## Thesis (recorded BEFORE analysis, story gate section 13.1)
Across FY2010-FY2025, Nashville's actual revenues land close to budget in total in most years, but that aggregate closeness is carried by a small number of large lines, while a persistent set of fund, department, and object-account lines misses budget in the same direction year after year, and the largest misses in the most recent completed years are concentrated in a few funds and accounts.

## Claims most likely to be challenged
- Revenue amounts are recorded as negative numbers in this dataset (accounting sign convention). All variance figures in the brief are computed on absolute revenue magnitudes and printed as such; a reader comparing against the raw CSV will see negative values.
- "Budgeted" is the figure recorded in this view; the dataset does not state whether it is the adopted budget, an amended budget, or a final budget for each year. The brief does not claim which.
- A revenue line is one Fund / Department / Business Unit / Object Account combination (985 rows). Lines can appear, disappear, or be renamed across the 16-year window; consistency counts use only years where both a budgeted and an actual figure are recorded for that line.
- Variance is actual minus budgeted on magnitudes: positive means actual revenue exceeded the budgeted figure; negative means it fell short. No causal claim is made about why any line missed.

## Surprises / incomplete checks
- Surprise 1: FY2010's recorded actual matches its budget within 0.01% on 467 of 519 comparable lines (89.98%); every other year sits at 3.00-5.71%. FY2010 is printed for completeness; no finding rests on it.
- Surprise 2: FY2024's as-recorded -10.93% total is mostly a rename inside the data: "TN MNPS Basic Educ. Program" records a $280,000,000 budget and $0 actual while "MNPS TISA" records a $286,521,714 actual and no budget. Pair-combined, FY2024 is -2.23%. Both figures are printed.
- Surprise 3: the totals are close (+0.62% over 16 years) while the median comparable line-year misses by 23.29% - the closeness is offsetting, which refined the pre-analysis thesis (it is not only a few large lines that carry the total).
- Incomplete check: the view does not state whether each year's budgeted column is the adopted, amended, or final budget. Flagged in the brief, Methods, and verification.md; cannot be completed from this dataset.
- Fusion with the 2026-11-28 Parcels brief: OMITTED. The two datasets share no key and no supported joint statement; sources.md records the omission and the reason.
- First use of the Metro Budget to Actual Revenues view in this series - flagged per section 11.3.

## Cold-reader gate
- Completed 2026-11-29; verbatim return in verification.md. Point matches thesis; memorable number is the headline (-$79,011,227); bored at the year-by-year list (recorded, no figure changed). Story gate PASS.
