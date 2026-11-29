# Nashville's revenue ledger: FY2025 came in $79.0 million under budget, and the FY2024 gap is mostly one renamed line

**One-line summary:** In FY2025, the most recent completed year in Metro's budget-to-actual revenue view, actual revenue on the 367 comparable revenue lines was $3,191,098,373 against $3,270,109,600 budgeted, a variance of -$79,011,227 (-2.42 percent, derived).

Start with how this dataset records money. Machine Readable pulled the full Metro Budget to Actual Revenues view from Metro's ArcGIS service on November 29, 2026; the pulled row count matches the server's own count exactly (985). One row is one revenue line - a Fund / Department / Business Unit / Object Account combination - carrying a budgeted and an actual revenue figure for each fiscal year from FY2010 through FY2025. Revenue amounts are recorded predominantly as negative numbers in the source (99.84 percent of nonzero budgeted cells and 95.14 percent of nonzero actual cells are negative, an accounting sign convention), and a zero encodes no recorded figure: the view contains no blank year cells. Every figure in this brief is computed on absolute magnitudes, and variance is printed everywhere as actual minus budgeted on those magnitudes: a positive variance means actual revenue exceeded the budgeted figure, a negative variance means it fell short.

A line-year counts in a variance only when the line records a budget above zero and records an actual for that year (the comparable rule). Across the 16 years that gives 6,337 comparable line-years out of 15,760 line-year cells. Actual revenue recorded on lines with no recorded budget for that year is excluded from every variance figure and is reported separately in the Methods section, because a variance against no recorded budget is not defined in this dataset.

## The sixteen years

On comparable lines, the 16-year totals are $35,783,548,802 budgeted and $36,006,017,724 actual, a variance of +$222,468,922 (+0.62 percent, derived). The year-by-year totals (all derived, comparable lines only):

- FY2010: $1,736,383,302 budgeted, $1,736,383,303 actual, variance +$1 (0.00 percent), 519 comparable lines. See the recording note below before using this year.
- FY2011: $1,585,618,200 budgeted, $1,582,166,873 actual, -0.22 percent, 425 lines.
- FY2012: $1,630,228,700 budgeted, $1,643,125,114 actual, +0.79 percent, 397 lines.
- FY2013: $1,745,311,900 budgeted, $1,763,825,034 actual, +1.06 percent, 401 lines.
- FY2014: $1,779,534,700 budgeted, $1,804,842,527 actual, +1.42 percent, 394 lines.
- FY2015: $1,867,386,300 budgeted, $1,901,505,502 actual, +1.83 percent, 385 lines.
- FY2016: $1,918,589,600 budgeted, $1,965,702,076 actual, +2.46 percent, 383 lines.
- FY2017: $2,046,209,500 budgeted, $2,048,217,657 actual, +0.10 percent, 382 lines.
- FY2018: $2,188,574,600 budgeted, $2,140,752,390 actual, -2.19 percent, 376 lines.
- FY2019: $2,262,654,300 budgeted, $2,276,599,789 actual, +0.62 percent, 411 lines.
- FY2020: $2,362,533,500 budgeted, $2,268,970,476 actual, -3.96 percent, 412 lines.
- FY2021: $2,489,832,100 budgeted, $2,696,702,945 actual, +8.31 percent, 407 lines.
- FY2022: $2,653,788,100 budgeted, $2,942,048,971 actual, +10.86 percent, 361 lines.
- FY2023: $2,953,600,900 budgeted, $3,110,889,636 actual, +5.33 percent, 356 lines.
- FY2024: $3,293,193,500 budgeted, $2,933,187,057 actual, -10.93 percent, 361 lines, as recorded. See the BEP/TISA section below: with one renamed state line pair combined, FY2024 is -2.23 percent (derived sensitivity).
- FY2025: $3,270,109,600 budgeted, $3,191,098,373 actual, -2.42 percent, 367 lines.

Recording note on FY2010: on 467 of its 519 comparable lines (89.98 percent, derived), the recorded actual matches the recorded budget to within 0.01 percent. No other year is close to that pattern (the next highest share is 5.71 percent, in FY2015). The FY2010 actual column as recorded therefore tracks the budget column line by line, and this brief prints FY2010 for completeness while resting no finding on it.

The totals sit close to budget in most years while the individual lines do not. Across all 6,337 comparable line-years, the median line misses its budget by 23.29 percent in one direction or the other (derived); 24.96 percent of line-years land within 5 percent of budget, 34.18 percent within 10 percent, and 48.35 percent land more than 25 percent away from their budgeted figure. Line-years split 45.02 percent over budget, 49.17 percent under, and 5.81 percent exactly on it. The aggregate closeness is an offsetting pattern: over- and under-performing lines cancel in the total.

Human scale (derived): the FY2025 variance of -$79,011,227 is about -$216,469 for each day of that fiscal year, against budgeted revenue of about $8,959,204 per day.

## The BEP/TISA rename inside FY2024

The FY2024 total as recorded (-10.93 percent) is dominated by one pair of lines in the MNPS General Purpose fund. The line recorded as "TN MNPS Basic Educ. Program" carries a FY2024 budget of $280,000,000 and a recorded FY2024 actual of $0; in FY2025 it records no budget. A second line, recorded as "MNPS TISA," records no FY2024 budget and a FY2024 actual of $286,521,714; in FY2025 it carries the $280,000,000 budget, with an actual of $277,739,472 (-0.81 percent, derived). In FY2023 the older line carried a $257,743,000 budget and a $253,677,541 actual, and the newer line recorded nothing.

Read as a pair, the two lines record $280,000,000 budgeted and $286,521,714 actual in FY2024 (+2.33 percent, derived). Adding the newer line's recorded FY2024 actual to the FY2024 comparable total - it is excluded by the comparable rule because the line records no FY2024 budget - gives a FY2024 variance of -$73,484,729 (-2.23 percent, derived sensitivity), in place of the as-recorded -$360,006,443 (-10.93 percent). Both figures are printed because the dataset records both: the as-recorded total is what the view's columns sum to under the stated rule, and the pair-combined figure is what the same year looks like when a renamed line is followed across the rename. This brief makes no claim about the program behind the two labels; the rename pattern is what the recorded rows show.

## The most recent years: FY2024 and FY2025

By fund, FY2024 and FY2025 combined, as recorded (derived; comparable line-years in parentheses):

- MNPS General Purpose: $2,456,051,700 budgeted, $2,089,064,054 actual, -14.94 percent (65 line-years). This figure includes the BEP/TISA rename above; on the pair-combined reading, most of this fund's two-year variance is the rename, not a revenue change.
- GSD General: $2,867,464,300 budgeted, $2,815,936,524 actual, -1.80 percent (530 line-years).
- USD General: $369,879,900 budgeted, $353,857,263 actual, -4.33 percent (43 line-years).
- MNPS Debt Service: $259,509,200 budgeted, $252,493,689 actual, -2.70 percent (28 line-years; group built from fewer than 30 comparable line-years).
- GSD Debt Service: $572,686,500 budgeted, $575,302,397 actual, +0.46 percent (38 line-years).
- USD Debt Service: $37,711,500 budgeted, $37,631,504 actual, -0.21 percent (24 line-years; group built from fewer than 30 comparable line-years).

By department, the largest two-year variances are MNPS at -13.77 percent (-$374,003,157, 93 line-years, including the rename) and Administrative at -2.93 percent (-$85,965,279, 130 line-years). The largest positive department variances are the Sheriff at +28.68 percent (+$12,313,820, 16 line-years; fewer than 30, so the percentage is printed with its count) and Fire at +22.69 percent (+$12,068,525, 35 line-years).

By object account, the largest two-year dollar variances are the renamed state line itself (-$280,000,000, the single FY2024 line-year described above), Real Prop-current at -2.51 percent (-$74,054,381, 12 line-years across the funds that record it), and Local Option Sales Tax at -3.94 percent (-$57,235,284, 7 line-years). Account groups aggregate the same account label across funds, so their line-year counts are small by construction and are printed with every percentage.

The largest individual lines in FY2024-FY2025, after the renamed state line, are sales-tax and property-tax lines: MNPS Local Option Sales Tax -$32,613,800 (-4.14 percent, derived), GSD General Local Option Sales Tax -$31,504,851 (-5.95 percent), GSD General Real Prop-current -$29,719,201 (-2.47 percent), and MNPS Real Prop-current -$28,891,911 (-3.14 percent). The largest positive line variances are GSD General In Lieu-current at +$13,685,984 (+10.13 percent) and the Sheriff's Jail Inmate Reimbursment line (spelling as recorded) at +$13,457,208 (+38.34 percent, 2 line-years).

## Lines that miss the same way, year after year

Restricting to lines with at least five comparable years and counting direction by year, a set of lines records actual under budget in at least 8 years and over budget in at most 2 (totals across each line's comparable years, derived):

- TN MNPS Basic Educ. Program (MNPS): under in 13 of 15 comparable years, total -8.37 percent (-$327,042,414). The total includes the FY2024 rename year printed above; excluding FY2024, the line's earlier years still record under-budget actuals in most years.
- Delinqnt RealPrpTaxSold-cur yr (Administrative; spelling as recorded): under in 10 of 12 years, total -15.36 percent (-$19,302,833).
- Athletic Fees (Parks): under in 14 of 16 years, total -9.17 percent (-$2,488,700).
- Workshop/Seminar Fees (Parks): under in 11 of 12 years, total -30.82 percent (-$1,702,634).
- Gen Services Support (General Services): under in 9 of 11 years, total -57.33 percent (-$1,388,725).

And in the other direction (over in at least 8 years, under in at most 2):

- Elctd Officls-Comm & Fees (County Clerk; spelling as recorded): over in 15 of 16 years, total +23.86 percent (+$26,109,248).
- Temp Street Close Permit (Nashville Department of Transportation): over in 13 of 16 years, total +28.66 percent (+$8,282,489).
- Gas Code Permit (Codes Administration): over in 14 of 16 years, total +19.84 percent (+$5,356,785).
- Transfer Dept Indirect Admin (Administrative): over in 14 of 15 years, total +95.99 percent (+$2,544,581).
- ACSI EMS EMSM Collections (Fire): over in 9 of 10 years, total +87.29 percent (+$2,189,495).
- Short-term Rental Permit (Codes Administration): over in 10 of 10 comparable years, total +18.21 percent (+$1,964,980).

Across all 16 years by fund (derived): GSD General +2.51 percent (+$384,172,218), MNPS Debt Service +2.83 percent (+$41,141,512), USD General +0.12 percent (+$2,471,585), MNPS General Purpose -0.85 percent (-$118,728,893), GSD Debt Service -3.06 percent (-$85,148,330), USD Debt Service -0.46 percent (-$1,439,171).

## What this might mean

One reading of the line-level pattern is that the budgeted figures for a recurring set of lines are set from a base that the recorded actuals do not follow: fee and permit lines that record over budget in 13 to 15 of 16 years, and fee lines that record under budget in 11 to 14 of 16 years, keep their direction across administrations, economic cycles, and a pandemic year. On that reading, the total's closeness to budget is produced each year by offsetting line-level patterns that are individually persistent, and a budget built line by line from recent actuals on the persistent lines would record smaller line-level variances even if the total barely moved.

The strongest alternative explanation is that the budgeted column in this view may not be the same kind of figure in every year or for every line - the view does not state whether each year's budgeted figure is the adopted budget, an amended budget, or a final budget, and internal transfer and reimbursement lines (the largest consistent over-performer by percentage is an internal transfer line, at +95.99 percent) can be budgeted as placeholders and settled at actual cost. On that reading, part of the persistent line-level variance measures how the budget document is assembled rather than how revenue performed, and the dataset alone cannot separate the two. The FY2024 rename and the FY2010 recording pattern are printed above as the two places where the dataset's own recording practices demonstrably move a headline figure.

## Who can act

- **Metro Department of Finance (Office of Management and Budget)**, which assembles the budget and publishes this view: the lever is the line-level budget base for the persistent lines - printing, for each line that has missed in the same direction in 8 or more of the last 10 recorded years, the budgeted figure alongside the trailing actuals in the budget document itself. Cost class: low-cost operational change (a tabulation of this same dataset). Outcome measure: the count of same-direction persistent lines and the median line-level variance in this same view on a later pull.
- **Metro Council Budget and Finance Committee**, which adopts the budget: the lever is requesting the pair-combined presentation for any line that is renamed, split, or replaced between budget years, so a rename does not record as a -100 percent line and a +$286.5 million unbudgeted actual in the same year. Cost class: low-cost operational change. Outcome measure: renamed-line pairs identified and combined in this view's documentation on a later pull.
- **Metro Department of Finance**, for the published record itself: the lever is documenting two recording practices in the view's metadata - what the FY2010 actual column records (it matches budget within 0.01 percent on 89.98 percent of comparable lines), and whether each year's budgeted column is the adopted or a later amended figure. Cost class: low-cost operational change. Outcome measure: the view's field descriptions on a later pull.

## Methods

- Snapshot: Metro Budget to Actual Revenues view (Metro_Budget_to_Actual_Revenues_(FY2010_-_Present)_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County, pulled November 29, 2026; server count 985, pulled rows 985. Exact date range: fiscal years 2010 through 2025, the 16 paired budgeted/actual column pairs in the view (field names vary by year in the source - FY2010_*, FY_14_*, FY18_Budgeted with FY_18_Actual, FY2020_* - and the pairing used is recorded in code/years.py and verified in the audit).
- Sign and zeros: amounts are recorded predominantly as negative numbers; all figures use absolute magnitudes. A zero in a year column encodes no recorded figure (the view has no blank year cells). A line-year is comparable only when the budgeted figure is recorded and above zero and an actual is recorded; a recorded zero actual against a recorded budget would be comparable, and none of the totals rests on treating zero as an actual where no budget exists.
- Excluded actuals: actual revenue recorded on lines with no recorded budget for that year is excluded from every variance: $428,898,002 in FY2024 (including the TISA line's $286,521,714) and $167,817,527 in FY2025, with the full per-year table in stats.json (recording_artifacts_by_year). Readers comparing citywide revenue totals from other Metro publications should expect this brief's comparable-line totals to differ from all-lines totals by those amounts.
- Categories: fund, department, and account labels are the view's own descriptions. Code-to-description mapping is one-to-one for every code in the file (6 funds, 42 departments, 267 business units, 360 object accounts; audit Counters in data/audit_output.txt), and all 985 rows carry distinct Fund/Department/Business Unit/Object Account keys, so no line is double-counted. The one category change visible inside the window is the BEP/TISA pair, handled in its own section above. Whether labels changed in ways that keep the same description string cannot be determined from this view.
- Causality: no causal claim is made. The brief describes recorded variances and their persistence; it does not attribute any year's variance to a policy, an economic condition, or a forecasting practice, because the view records none of those.
- Exposure: variances are dollar-weighted totals over the comparable population, not samples; line-level percentages are printed with their line-year counts, and any group built from fewer than 30 comparable line-years is flagged where it appears.
- Budgeted-figure definition: the view does not state whether the budgeted column is the adopted, amended, or final budget for each year; no figure in this brief depends on which it is, and the limit is stated wherever a reading would.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/revenues_raw.csv.
