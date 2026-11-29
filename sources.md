# Sources - Nashville Metro Budget to Actual Revenues brief, 2026-11-29

Single primary source for every figure: **Metro Budget to Actual Revenues (FY2010 - Present) view (Metro_Budget_to_Actual_Revenues_(FY2010_-_Present)_view, ArcGIS FeatureServer layer 0)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Metro_Budget_to_Actual_Revenues_(FY2010_-_Present)_view/FeatureServer/0 - pulled 2026-11-29, server count 985, pulled rows 985 (data/revenues_raw.csv, data/pull_log.json). All variances are derived from this view on absolute magnitudes (sign convention in the brief's Methods) and labeled derived in the brief.

| Figure in brief | Fields | Basis |
|---|---|---|
| 985 lines; 6,337 comparable line-years | All 32 year columns (16 budgeted/actual pairs, code/years.py) | Comparable = budgeted recorded and > 0 in magnitude, actual recorded |
| FY2025: $3,270,109,600 budgeted, $3,191,098,373 actual, -2.42% | FY2025_Budgeted_Revenues, FY2025_Actual_Revenues | 367 comparable lines |
| FY2024 as recorded: -10.93%; pair-combined -2.23% | FY2024 pair + MNPS TISA line's FY2024 actual | Sensitivity printed in stats.json (fy2024_pair_combined_sensitivity) |
| BEP/TISA pair ($280,000,000 budget; $0 / $286,521,714 actuals) | Object_Account_Description = "TN MNPS Basic Educ. Program" / "MNPS TISA" | Rows as recorded, FY2023-FY2025 |
| 16-year totals: $35,783,548,802 / $36,006,017,724, +0.62% | All year pairs | Comparable population |
| Line-year distribution (median miss 23.29%; 48.35% more than 25% off) | All year pairs | Comparable line-years, magnitudes |
| FY2010 recording pattern (467 of 519 within 0.01%) | FY2010 pair | stats.json recording_artifacts_by_year |
| Excluded unbudgeted actuals (FY2024 $428,898,002; FY2025 $167,817,527) | All year pairs | Actual recorded where budgeted is zero/absent |
| Fund / department / account tables, recent and all-years | Fund_Description, Department_Description, Object_Account_Description | stats.json group tables, line-year counts printed |
| Consistent missers (direction counts by line) | Line key = Fund/Department/Business_Unit/Object_Account | Lines with 5+ comparable years; thresholds in brief |

No second dataset is used. No figure is taken from any other publication. No fusion or comparison with the 2026-11-28 Parcels brief is printed: the two datasets share no key and no figure in either supports a joint statement, so the fusion note is omitted rather than constructed.
