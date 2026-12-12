"""How is engagement trending? Monthly DAU, MAU, stickiness and reach of the active base.

Run from the repo root: poetry run python outputs/2026-11-29_engagement-health-trend/analysis.py
"""

from pathlib import Path

import pandas as pd

from helpers import charts, checks

RUN = Path("outputs/2026-11-29_engagement-health-trend")
AS_OF = pd.Timestamp("2026-09-24")  # the data ends here; treat it as today
LATEST = pd.Period("2026-08", "M")  # latest closed month
YEAR_AGO = pd.Period("2025-08", "M")  # same month a year earlier, before the spike
POST_SPIKE = pd.Period("2025-10", "M")  # first full month after the September 2025 spike
SPIKE = pd.Period("2025-09", "M")
PRIOR_3 = pd.period_range("2026-05", "2026-07", freq="M")

(RUN / "data").mkdir(parents=True, exist_ok=True)

# --- Activity -------------------------------------------------------------
act = pd.read_csv("data/user_activity_metrics.csv", parse_dates=["date"])
act["date"] = act["date"].dt.normalize()

edges = checks.date_boundaries(act, "date", freq="M")
print("CHECK date_boundaries:", edges["summary"])

act["month"] = act["date"].dt.to_period("M")
act["stickiness"] = act["dau"] / act["mau"]
monthly = (
    act.groupby("month")
    .agg(days=("date", "size"), dau=("dau", "mean"), wau=("wau", "mean"),
         mau=("mau", "mean"), stickiness=("stickiness", "mean"))
    .reset_index()
)
# Keep only complete months: drop the partial last month if the check found one.
if edges["last_partial"]:
    monthly = monthly[monthly["month"] != pd.Period(edges["last_period"], "M")]
if edges["first_partial"]:
    monthly = monthly[monthly["month"] != pd.Period(edges["first_period"], "M")]
# The first month's MAU covers fewer than 30 days of history (data starts
# 2024-01-01), so MAU is undercounted and stickiness inflated. Drop it.
warmup = act["date"].min().to_period("M")
monthly = monthly[monthly["month"] != warmup]
print(f"CHECK warm-up: dropped {warmup}, whose 30-day MAU window is not yet full.")
monthly["period"] = "pre-spike"
monthly.loc[monthly["month"] == SPIKE, "period"] = "spike"
monthly.loc[monthly["month"] > SPIKE, "period"] = "post-spike"

# --- Active subscription base at each month end ----------------------------
subs = pd.read_csv("data/subscriptions.csv", parse_dates=["start_date", "end_date"])
subs["start_day"] = subs["start_date"].dt.normalize()
subs["end_day"] = subs["end_date"].dt.normalize()
future_starts = int((subs["start_day"] > AS_OF).sum())
print(f"CHECK future starts: excluded {future_starts:,} of {len(subs):,} subscriptions "
      f"that start after {AS_OF.date()}.")
subs = subs[subs["start_day"] <= AS_OF]

rows = []
for m in monthly["month"]:
    month_end = m.end_time.normalize()
    live = subs[(subs["start_day"] <= month_end)
                & (subs["end_day"].isna() | (subs["end_day"] > month_end))]
    counts = live["plan"].value_counts()
    rows.append({"month": m, "active_base": len(live),
                 "free": int(counts.get("free", 0)),
                 "monthly_plan": int(counts.get("monthly", 0)),
                 "annual_plan": int(counts.get("annual", 0))})
base = pd.DataFrame(rows)

latest_base = base[base["month"] == LATEST].iloc[0]
split = checks.parts_sum_to_total(
    [latest_base["free"], latest_base["monthly_plan"], latest_base["annual_plan"]],
    latest_base["active_base"],
)
print(f"CHECK parts_sum_to_total ({LATEST} base by plan):", split["summary"])

fan = checks.join_fan_out(monthly, base, on="month")
print("CHECK join_fan_out (monthly activity to base):", fan["summary"])
monthly = monthly.merge(base, on="month", how="left")
monthly["reach"] = monthly["mau"] / monthly["active_base"]
# Review finding 1: actives grow with the base, so measure daily use per subscriber too.
monthly["dau_per_base"] = monthly["dau"] / monthly["active_base"]

# --- Save tables ---------------------------------------------------------
out = monthly.copy()
out["month"] = out["month"].astype(str)
out.round(4).to_csv(RUN / "data/monthly_engagement.csv", index=False)

by_period = (
    monthly[monthly["period"] != "spike"]
    .groupby("period")[["dau", "mau", "stickiness", "reach", "dau_per_base"]].mean()
    .reindex(["pre-spike", "post-spike"])
)
by_period.round(4).to_csv(RUN / "data/engagement_by_period.csv")


def at(month, col):
    return float(monthly.loc[monthly["month"] == month, col].iloc[0])


def prior3(col):
    return float(monthly.loc[monthly["month"].isin(PRIOR_3), col].mean())


# Review finding 2: the year-ago comparison crosses the known September 2025
# anomaly, so October 2025 (first month after it) is the primary baseline for
# the ratios. The year-ago comparison is kept, with the anomaly named.
headline = []
for col, name in [("stickiness", "avg stickiness (DAU / MAU)"),
                  ("dau_per_base", "avg DAU per active subscription"),
                  ("reach", "avg reach (MAU / active base)")]:
    now, ps, yr, p3 = at(LATEST, col), at(POST_SPIKE, col), at(YEAR_AGO, col), prior3(col)
    headline.append({"metric": name, "latest": now, "post_spike": ps, "year_ago": yr,
                     "prior_3_months": p3,
                     "change_vs_post_spike": (now - ps) * 100,
                     "change_vs_year_ago": (now - yr) * 100,
                     "change_vs_prior_3": (now - p3) * 100,
                     "unit": "percentage points"})
for col, name in [("dau", "avg DAU"), ("mau", "avg MAU"), ("active_base", "active base")]:
    now, ps, yr, p3 = at(LATEST, col), at(POST_SPIKE, col), at(YEAR_AGO, col), prior3(col)
    headline.append({"metric": name, "latest": now, "post_spike": ps, "year_ago": yr,
                     "prior_3_months": p3,
                     "change_vs_post_spike": now / ps - 1,
                     "change_vs_year_ago": now / yr - 1,
                     "change_vs_prior_3": now / p3 - 1,
                     "unit": "relative %"})
headline = pd.DataFrame(headline)
H = headline.set_index("metric")
headline.round(4).to_csv(RUN / "data/headline.csv", index=False)

# --- Charts ----------------------------------------------------------------
x = out["month"].tolist()
stick_ps = H.loc["avg stickiness (DAU / MAU)"]
fig = charts.line(
    x, {"DAU / MAU": monthly["stickiness"].round(3).tolist()},
    title=(f"Stickiness stepped down at the September 2025 spike and has drifted "
           f"{stick_ps['change_vs_post_spike']:+.1f} pp since October 2025"),
    highlight="DAU / MAU", ylabel="Average daily / monthly actives",
    source="Source: user_activity_metrics, complete months 2024-02 to 2026-08",
)
fig.axes[0].set_xticks(range(0, len(x), 3))
fig.axes[0].set_xticklabels(x[::3], rotation=90)
charts.save(fig, RUN / "charts/stickiness_trend.png")

mau_chg = H.loc["avg MAU", "change_vs_year_ago"]
base_chg = H.loc["active base", "change_vs_year_ago"]
dau_chg = H.loc["avg DAU", "change_vs_year_ago"]
fig = charts.line(
    x, {"Active base": monthly["active_base"].round(0).tolist(),
        "MAU": monthly["mau"].round(0).tolist(), "DAU": monthly["dau"].round(0).tolist()},
    title=(f"Monthly actives ({mau_chg:+.0%}) grew with the base ({base_chg:+.0%}) "
           f"since August 2025; daily actives grew only {dau_chg:+.0%}"),
    highlight="DAU", ylabel="Users",
    source="Source: user_activity_metrics, complete months 2024-02 to 2026-08",
)
fig.axes[0].set_xticks(range(0, len(x), 3))
fig.axes[0].set_xticklabels(x[::3], rotation=90)
charts.save(fig, RUN / "charts/active_users_trend.png")

# --- Print headline numbers -------------------------------------------------
print()
print(f"Latest closed month {LATEST}. Primary baseline {POST_SPIKE} (first month after "
      f"the spike); also {PRIOR_3[0]} to {PRIOR_3[-1]}, and {YEAR_AGO}, which sits "
      f"before the September 2025 anomaly.")
for _, r in headline.iterrows():
    if r["unit"] == "relative %":
        print(f"{r['metric']}: {r['latest']:,.0f} vs {r['post_spike']:,.0f} in {POST_SPIKE} "
              f"({r['change_vs_post_spike']:+.1%} relative), vs {r['prior_3_months']:,.0f} "
              f"prior 3 months ({r['change_vs_prior_3']:+.1%} relative), vs "
              f"{r['year_ago']:,.0f} in {YEAR_AGO}, across the anomaly "
              f"({r['change_vs_year_ago']:+.1%} relative)")
    else:
        print(f"{r['metric']}: {r['latest']:.3f} vs {r['post_spike']:.3f} in {POST_SPIKE} "
              f"({r['change_vs_post_spike']:+.1f} pp), vs {r['prior_3_months']:.3f} "
              f"prior 3 months ({r['change_vs_prior_3']:+.1f} pp), vs {r['year_ago']:.3f} "
              f"in {YEAR_AGO}, across the anomaly ({r['change_vs_year_ago']:+.1f} pp)")
print("Period means (spike month excluded):")
for p, r in by_period.iterrows():
    print(f"  {p}: DAU {r['dau']:,.0f}, MAU {r['mau']:,.0f}, "
          f"stickiness {r['stickiness']:.3f}, DAU per subscription "
          f"{r['dau_per_base']:.3f}, reach {r['reach']:.3f}")
print(f"Active base {LATEST}: {int(latest_base['active_base']):,} "
      f"(free {int(latest_base['free']):,}, monthly {int(latest_base['monthly_plan']):,}, "
      f"annual {int(latest_base['annual_plan']):,})")
