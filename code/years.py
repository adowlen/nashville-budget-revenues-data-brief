"""Shared year-column map. Field names are inconsistent in the source service
(FY2010_*, FY_14_*, FY18_Budgeted with FY_18_Actual, FY2020_*); this map is the
single place that pairing is defined, and audit.py verifies every name exists."""
YEARS = {
    2010: ("FY2010_Budgeted_Revenues", "FY2010_Actual_Revenues"),
    2011: ("FY2011_Budgeted_Revenues", "FY2011_Actual_Revenues"),
    2012: ("FY2012_Budgeted_Revenues", "FY2012_Actual_Revenues"),
    2013: ("FY2013_Budgeted_Revenues", "FY2013_Actual_Revenues"),
    2014: ("FY_14_Budgeted_Revenues", "FY_14_Actual_Revenues"),
    2015: ("FY_15_Budgeted_Revenues", "FY_15_Actual_Revenues"),
    2016: ("FY_16_Budgeted_Revenues", "FY_16_Actual_Revenues"),
    2017: ("FY_17_Budgeted_Revenues", "FY_17_Actual_Revenues"),
    2018: ("FY18_Budgeted_Revenues", "FY_18_Actual_Revenues"),
    2019: ("FY_19_Budgeted_Revenues", "FY_19_Actual_Revenues"),
    2020: ("FY2020_Budgeted_Revenues", "FY2020_Actual_Revenues"),
    2021: ("FY2021_Budgeted_Revenues", "FY2021_Actual_Revenues"),
    2022: ("FY2022_Budgeted_Revenues", "FY2022_Actual_Revenues"),
    2023: ("FY2023_Budgeted_Revenues", "FY2023_Actual_Revenues"),
    2024: ("FY2024_Budgeted_Revenues", "FY2024_Actual_Revenues"),
    2025: ("FY2025_Budgeted_Revenues", "FY2025_Actual_Revenues"),
}
