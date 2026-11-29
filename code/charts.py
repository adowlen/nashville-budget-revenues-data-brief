"""Charts for the Nashville budget revenues brief. Brand palette: charcoal #232323, amber #E8A33D, teal #2A9D8F.
All figures are on absolute revenue magnitudes; variance = actual - budgeted (see stats.json sign_convention)."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = __file__.rsplit("/code/", 1)[0]
S = json.load(open(ROOT + "/stats.json"))
CHAR, AMBER, TEAL, GREY = "#232323", "#E8A33D", "#2A9D8F", "#8A8A8A"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": CHAR, "text.color": CHAR,
                     "axes.labelcolor": CHAR, "xtick.color": CHAR, "ytick.color": CHAR})
FOOT = "Source: Metro Budget to Actual Revenues view (FY2010-Present), pulled 2026-11-29, 985 revenue lines. Magnitudes; variance = actual - budgeted. Derived."

def save(fig, name):
    fig.tight_layout(); fig.savefig(ROOT + "/charts/" + name, dpi=160, bbox_inches="tight"); plt.close(fig); print(name)

by = S["by_year"]
years = [int(y) for y in by]
vpct = [by[str(y)]["variance_pct"] for y in years]
fig, ax = plt.subplots(figsize=(10, 4.4))
colors = [GREY if y == 2010 else (TEAL if v >= 0 else AMBER) for y, v in zip(years, vpct)]
ax.bar([str(y) for y in years], vpct, color=colors)
for i, v in enumerate(vpct): ax.text(i, v + (0.35 if v >= 0 else -0.9), f"{v:+.2f}%", ha="center", fontsize=9)
ax.axhline(0, color=CHAR, lw=0.8)
ax.set_ylabel("Total variance, actual vs budgeted (%)")
ax.set_title("Revenue variance by fiscal year, FY2010-FY2025 (comparable lines only)", loc="left", fontweight="bold")
ax.text(3.4, 7.6, "FY2010: actuals match budget\non 90% of lines (recording artifact)", fontsize=8, color=CHAR)
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_variance_by_year.png")

fig, ax = plt.subplots(figsize=(10, 4.4))
ax.plot(years, [by[str(y)]["budgeted_usd"] / 1e9 for y in years], marker="o", color=CHAR, label="Budgeted ($B, magnitudes)")
ax.plot(years, [by[str(y)]["actual_usd"] / 1e9 for y in years], marker="s", color=TEAL, label="Actual ($B, magnitudes)")
ax.set_ylabel("Revenue ($ billions)"); ax.legend(frameon=False, loc="upper left")
ax.set_title("Budgeted vs actual revenue totals, FY2010-FY2025 (comparable lines only)", loc="left", fontweight="bold")
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_budgeted_vs_actual_totals.png")

fr = S["by_fund_recent_2024_2025"]
items = sorted(fr.items(), key=lambda kv: kv[1]["variance_usd"])
fig, ax = plt.subplots(figsize=(9.5, 4.4))
ax.barh([k for k, _ in items], [v["variance_usd"] / 1e6 for _, v in items],
        color=[TEAL if v["variance_usd"] >= 0 else AMBER for _, v in items])
for i, (_, v) in enumerate(items):
    txt = f"{v['variance_pct']:+.2f}% (${v['variance_usd']/1e6:+,.0f}M)"
    if v["variance_usd"] < -100e6:
        ax.text(v["variance_usd"] / 1e6 + 10, i, txt, va="center", ha="left", color="white", fontweight="bold")
    else:
        ax.text(v["variance_usd"] / 1e6 + (6 if v["variance_usd"] >= 0 else -6), i, txt, va="center",
                ha="left" if v["variance_usd"] >= 0 else "right")
ax.set_xlim(-430, 130); ax.axvline(0, color=CHAR, lw=0.8)
ax.set_xlabel("Variance, actual - budgeted, FY2024+FY2025 combined ($ millions)")
ax.set_title("Variance by fund, FY2024-FY2025 combined (as recorded; MNPS includes the BEP/TISA rename)", loc="left", fontweight="bold", fontsize=10.5)
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_variance_by_fund_recent.png")

cu = S["consistent_under_lines"][:5] + S["consistent_over_lines"][:5]
cu = sorted(cu, key=lambda d: d["variance_pct"])
labels = [d["label"].split(" / ")[-1] + f" ({d['comparable_years']} yrs)" for d in cu]
fig, ax = plt.subplots(figsize=(9.5, 5.0))
ax.barh(labels, [d["variance_pct"] for d in cu], color=[AMBER if d["variance_pct"] < 0 else TEAL for d in cu])
for i, d in enumerate(cu):
    if d["variance_pct"] < -40:
        ax.text(d["variance_pct"] + 2, i, f"{d['variance_pct']:+.1f}% total", va="center", ha="left", color="white", fontweight="bold")
    else:
        ax.text(d["variance_pct"] + (2 if d["variance_pct"] >= 0 else -2), i, f"{d['variance_pct']:+.1f}% total",
                va="center", ha="left" if d["variance_pct"] >= 0 else "right")
ax.axvline(0, color=CHAR, lw=0.8); ax.set_xlim(-70, 115)
ax.set_xlabel("Total variance % across all comparable years (lines missing the same way in 8+ years)")
ax.set_title("Most consistent missers: same-direction lines, FY2010-FY2025", loc="left", fontweight="bold")
fig.text(0.005, 0.005, FOOT, fontsize=8, color=GREY)
save(fig, "chart_consistent_missers.png")
