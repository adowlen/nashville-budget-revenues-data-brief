"""Build stats.json for the Nashville budget-to-actual revenues brief.
Sign rule (from audit): all amounts on absolute magnitudes. A line-year is comparable only
when budgeted is recorded and |budgeted| > 0 and actual is recorded."""
import json, sys
import pandas as pd
import numpy as np

ROOT = __file__.rsplit("/code/", 1)[0]
sys.path.insert(0, ROOT + "/code")
from years import YEARS

df = pd.read_csv(ROOT + "/data/revenues_raw.csv")
N = len(df)
for c in ["Fund_Description", "Department_Description", "Business_Unit_Description", "Object_Account_Description"]:
    df[c] = df[c].fillna("").astype(str).str.strip()
df["line_key"] = (df["Fund"].astype(str) + "|" + df["Department"].astype(str) + "|" +
                  df["Business_Unit"].astype(str) + "|" + df["Object_Account"].astype(str))
df["line_label"] = (df["Fund_Description"] + " / " + df["Department_Description"] +
                    " / " + df["Object_Account_Description"])

# Long comparable frame
recs = []
for y, (b, a) in YEARS.items():
    bv = pd.to_numeric(df[b], errors="coerce"); av = pd.to_numeric(df[a], errors="coerce")
    sub = pd.DataFrame({"year": y, "line_key": df["line_key"], "line_label": df["line_label"],
                        "fund": df["Fund_Description"], "dept": df["Department_Description"],
                        "acct": df["Object_Account_Description"],
                        "budgeted_mag": bv.abs(), "actual_mag": av.abs(),
                        "budgeted_raw_null": bv.isna(), "actual_raw_null": av.isna()})
    recs.append(sub)
long = pd.concat(recs, ignore_index=True)
comp = long[long["budgeted_mag"].notna() & (long["budgeted_mag"] > 0) & long["actual_mag"].notna()].copy()
comp["variance"] = comp["actual_mag"] - comp["budgeted_mag"]
comp["variance_pct"] = 100 * comp["variance"] / comp["budgeted_mag"]
comp["abs_var_pct"] = comp["variance_pct"].abs()
comp["direction"] = np.where(comp["variance"] > 0, "over", np.where(comp["variance"] < 0, "under", "exact"))

def agg(frame):
    B = float(frame["budgeted_mag"].sum()); A = float(frame["actual_mag"].sum())
    return {"budgeted_usd": B, "actual_usd": A, "variance_usd": A - B,
            "variance_pct": round(100 * (A - B) / B, 2) if B else None,
            "comparable_line_years": int(len(frame))}

by_year = {}
for y in sorted(YEARS):
    by_year[str(y)] = agg(comp[comp["year"] == y])
    by_year[str(y)]["lines_in_file"] = N
    by_year[str(y)]["lines_with_recorded_budget"] = int(long[(long["year"] == y) & long["budgeted_mag"].notna() & (long["budgeted_mag"] > 0)].shape[0])

def group_stats(col, frame):
    out = {}
    for k, sub in frame.groupby(col):
        d = agg(sub); d["years_present"] = int(sub["year"].nunique())
        out[str(k) if str(k) else "(blank)"] = d
    return dict(sorted(out.items(), key=lambda kv: -abs(kv[1]["variance_usd"])))

recent = comp[comp["year"].isin([2024, 2025])]
by_fund_all = group_stats("fund", comp)
by_fund_recent = group_stats("fund", recent)
by_dept_recent = group_stats("dept", recent)
by_acct_recent = group_stats("acct", recent)
by_acct_all = group_stats("acct", comp)

# Consistent missers: per line, over its comparable years
line_stats = []
for key, sub in comp.groupby("line_key"):
    if len(sub) < 5:
        continue
    d = agg(sub)
    line_stats.append({"line_key": key, "label": sub["line_label"].iloc[0],
                       "comparable_years": int(len(sub)),
                       "years_over": int((sub["direction"] == "over").sum()),
                       "years_under": int((sub["direction"] == "under").sum()),
                       "years_exact": int((sub["direction"] == "exact").sum()),
                       "mean_abs_var_pct": round(float(sub["abs_var_pct"].mean()), 2),
                       "median_abs_var_pct": round(float(sub["abs_var_pct"].median()), 2),
                       **d})
ls = pd.DataFrame(line_stats)
consistent_under = ls[(ls["years_under"] >= 8) & (ls["years_over"] <= 2)].sort_values("variance_usd").head(15)
consistent_over = ls[(ls["years_over"] >= 8) & (ls["years_under"] <= 2)].sort_values("variance_usd", ascending=False).head(15)
ll_rows = []
lab = recent.drop_duplicates("line_key").set_index("line_key")["line_label"]
for key, sub in recent.groupby("line_key"):
    d = agg(sub); d["line_key"] = key; d["label"] = lab[key]; ll_rows.append(d)
ll = pd.DataFrame(ll_rows).sort_values("variance_usd", key=lambda s: s.abs(), ascending=False).head(15)

total_all = agg(comp)
total_recent = agg(recent)
fy24, fy25 = by_year["2024"], by_year["2025"]
headline_year = 2025 if abs(fy25["variance_pct"] or 0) >= 0 else 2024

# Distribution of line-year |variance %| (comparable population)
dist = {"line_years": int(len(comp)),
        "share_within_5pct": round(100 * float((comp["abs_var_pct"] <= 5).mean()), 2),
        "share_within_10pct": round(100 * float((comp["abs_var_pct"] <= 10).mean()), 2),
        "share_over_25pct_off": round(100 * float((comp["abs_var_pct"] > 25).mean()), 2),
        "median_abs_var_pct": round(float(comp["abs_var_pct"].median()), 2),
        "share_over": round(100 * float((comp["direction"] == "over").mean()), 2),
        "share_under": round(100 * float((comp["direction"] == "under").mean()), 2),
        "share_exact": round(100 * float((comp["direction"] == "exact").mean()), 2)}

# Recording-artifact checks: per-year share of comparable lines whose actual matches budget
# within 0.01%, and actual recorded on lines with no recorded budget (excluded from variances).
artifact = {}
for y, (b, a) in YEARS.items():
    bv = pd.to_numeric(df[b], errors="coerce"); av = pd.to_numeric(df[a], errors="coerce")
    m = bv.notna() & (bv.abs() > 0) & av.notna()
    vpct = 100 * (av[m].abs() - bv[m].abs()) / bv[m].abs()
    unbudg = av[(bv.isna() | (bv.abs() == 0)) & av.notna() & (av.abs() > 0)]
    artifact[str(y)] = {"comparable": int(m.sum()),
                        "within_0_01pct": int((vpct.abs() <= 0.01).sum()),
                        "within_0_01pct_share": round(100 * float((vpct.abs() <= 0.01).mean()), 2),
                        "unbudgeted_actual_usd": float(unbudg.abs().sum()),
                        "unbudgeted_actual_lines": int(len(unbudg))}

# BEP -> TISA pair (category change visible inside the dataset)
def line_year(desc, y):
    b, a = YEARS[y]
    r = df[df["Object_Account_Description"] == desc]
    r = r[pd.to_numeric(r[b], errors="coerce").abs().fillna(0) + pd.to_numeric(r[a], errors="coerce").abs().fillna(0) > 0]
    if not len(r): return {"budgeted_usd": 0.0, "actual_usd": 0.0}
    return {"budgeted_usd": float(pd.to_numeric(r[b], errors="coerce").abs().sum()),
            "actual_usd": float(pd.to_numeric(r[a], errors="coerce").abs().sum())}
pair = {}
for y in (2023, 2024, 2025):
    bep, tisa = line_year("TN MNPS Basic Educ. Program", y), line_year("MNPS TISA", y)
    pair[str(y)] = {"bep": bep, "tisa": tisa,
                    "combined_budgeted_usd": bep["budgeted_usd"] + tisa["budgeted_usd"],
                    "combined_actual_usd": bep["actual_usd"] + tisa["actual_usd"]}
fy24_combined = {"budgeted_usd": fy24["budgeted_usd"],
                 "actual_usd": fy24["actual_usd"] + pair["2024"]["tisa"]["actual_usd"]}
fy24_combined["variance_usd"] = fy24_combined["actual_usd"] - fy24_combined["budgeted_usd"]
fy24_combined["variance_pct"] = round(100 * fy24_combined["variance_usd"] / fy24_combined["budgeted_usd"], 2)
fy24_combined["note"] = "derived sensitivity: FY2024 comparable totals plus the MNPS TISA line's recorded FY2024 actual ($286,521,700 approx., printed exactly in stats), which the comparable rule excludes because that line records no FY2024 budget; the BEP line's $280,000,000 FY2024 budget with $0 recorded actual stays in."

small_groups_flag = {
    "funds_total": int(comp["fund"].nunique()), "departments_total": int(comp["dept"].nunique()),
    "accounts_total": int(comp["acct"].nunique()),
    "note": "Group tables are dollar aggregates over comparable line-years, not case counts; any group built from fewer than 30 comparable line-years is flagged in its entry.",
}
for table in (by_fund_recent, by_dept_recent, by_acct_recent):
    for v in table.values():
        v["small_group_flag"] = bool(v["comparable_line_years"] < 30)

stats = {
  "dataset": "Metro Budget to Actual Revenues (FY2010 - Present) view (Metro_Budget_to_Actual_Revenues_(FY2010_-_Present)_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County",
  "snapshot_date": "2026-11-29", "rows": N, "server_count": 985,
  "unit": "one row = one revenue line (Fund / Department / Business Unit / Object Account combination) carrying paired budgeted and actual revenue columns for each fiscal year FY2010-FY2025",
  "date_range": "Fiscal years 2010 through 2025 (16 fiscal years), as recorded in the view pulled 2026-11-29",
  "sign_convention": "Revenue amounts are recorded predominantly as negative numbers in the source (accounting convention). All figures here use absolute magnitudes: variance = actual_mag - budgeted_mag; variance_pct = 100 * variance / budgeted_mag. Positive variance means actual revenue exceeded the budgeted figure.",
  "comparable_rule": "A line-year is comparable when budgeted is recorded, |budgeted| > 0, and actual is recorded. Non-comparable line-years (no recorded budget, zero budget, or no recorded actual) are excluded from every variance numerator and denominator and counted in the audit.",
  "total_all_years_comparable": total_all,
  "by_year": by_year,
  "line_year_distribution": dist,
  "recent_years": {"FY2024": fy24, "FY2025": fy25, "combined_2024_2025": total_recent},
  "by_fund_all_years": by_fund_all,
  "by_fund_recent_2024_2025": by_fund_recent,
  "by_department_recent_2024_2025": by_dept_recent,
  "by_account_recent_2024_2025": by_acct_recent,
  "by_account_all_years": by_acct_all,
  "consistent_under_lines": consistent_under.to_dict("records"),
  "consistent_over_lines": consistent_over.to_dict("records"),
  "largest_abs_variance_lines_recent": ll.to_dict("records"),
  "lines_with_5plus_comparable_years": int(len(ls)),
  "recording_artifacts_by_year": artifact,
  "bep_tisa_pair": pair,
  "fy2024_pair_combined_sensitivity": fy24_combined,
  "group_counts": small_groups_flag,
  "human_scale_derived": {},
}
# Human-scale conversion of the headline (FY2025 total variance): per day of the fiscal year
hv = fy25["variance_usd"]
stats["human_scale_derived"] = {
  "fy2025_variance_usd": hv,
  "fy2025_variance_per_day_usd": round(hv / 365, 2),
  "fy2025_budgeted_per_day_usd": round(fy25["budgeted_usd"] / 365, 2),
  "note": "derived: fiscal-year total divided by 365 days",
}
json.dump(stats, open(ROOT + "/stats.json", "w"), indent=1, default=str)
print(json.dumps({"by_year": by_year}, indent=1))
print("dist:", dist)
print("recent funds:", list(by_fund_recent.items())[:5])
print("consistent under:", consistent_under[["label", "comparable_years", "years_under", "variance_pct"]].to_dict("records")[:5] if len(consistent_under) else "none")
print("consistent over:", consistent_over[["label", "comparable_years", "years_over", "variance_pct"]].to_dict("records")[:5] if len(consistent_over) else "none")
print("largest recent lines:", ll[["label", "variance_usd", "variance_pct"]].to_dict("records")[:5])
