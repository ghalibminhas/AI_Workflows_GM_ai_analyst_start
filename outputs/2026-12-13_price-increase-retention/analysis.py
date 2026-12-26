"""Did the March 2026 price increase hurt retention, and for whom?

Monthly churn of monthly-plan subscribers before and after the $10 to $12
increase on 2026-03-01, with annual subscribers (no price change) as control.

Run from the repo root:
    poetry run python outputs/2026-12-13_price-increase-retention/analysis.py
"""

from pathlib import Path

import pandas as pd

from helpers import charts, checks

RUN = Path("outputs/2026-12-13_price-increase-retention")
AS_OF = pd.Timestamp("2026-09-24")  # the data ends here; treat it as today
PRE = pd.period_range("2025-09", "2026-02", freq="M")  # 6 months before the increase
POST = pd.period_range("2026-03", "2026-08", freq="M")  # 6 months after (last closed month)
PRE_LY = pd.period_range("2024-09", "2025-02", freq="M")  # same windows a year earlier
POST_LY = pd.period_range("2025-03", "2025-08", freq="M")
MONTHS = pd.period_range("2024-09", "2026-08", freq="M")
TENURE_BANDS = ["under 6 months", "6 to 12 months", "12 to 24 months", "over 24 months"]
# One-day batch starts (quirks.md): named, and checked by leaving them out.
BATCH_DAYS = [pd.Timestamp("2025-09-17"), pd.Timestamp("2026-07-30")]

(RUN / "data").mkdir(parents=True, exist_ok=True)

# --- Load and filter --------------------------------------------------------
subs = pd.read_csv("data/subscriptions.csv", parse_dates=["start_date", "end_date"])
subs["start"] = subs["start_date"].dt.normalize()
subs["end"] = subs["end_date"].dt.normalize()

n_all = len(subs)
subs = subs[subs["plan"] != "free"]  # free plans never end: out of churn
n_paid = len(subs)
future = int((subs["start"] > AS_OF).sum())
subs = subs[subs["start"] <= AS_OF]
print(f"CHECK filters: {n_all - n_paid:,} free subscriptions excluded; "
      f"{future:,} paid subscriptions starting after {AS_OF.date()} excluded; "
      f"{len(subs):,} paid subscriptions kept.")
# An end date after today is a scheduled cancellation: still active, not churned.
subs.loc[subs["end"] > AS_OF, "end"] = pd.NaT

ended = subs.dropna(subset=["end"])
edges = checks.date_boundaries(ended, "end", freq="M")
print("CHECK date_boundaries (end dates):", edges["summary"])

users = pd.read_csv("data/users.csv")
fan = checks.join_fan_out(subs, users[["user_id", "country", "device_type"]], on="user_id")
print("CHECK join_fan_out (subscriptions to users):", fan["summary"])
subs = subs.merge(users[["user_id", "country", "device_type"]], on="user_id", how="left")

# --- One row per subscriber per month at risk ------------------------------
rows = []
for m in MONTHS:
    m_start, m_end = m.start_time.normalize(), m.end_time.normalize()
    at_risk = subs[(subs["start"] < m_start) & (subs["end"].isna() | (subs["end"] >= m_start))]
    # Beam's tenure bands (corrections.md, 2026-12-26): calendar months from
    # start_date to the start of the period, four bands, exactly 24 in "over 24".
    starts = at_risk["start"].dt.to_period("M")
    tenure_months = (m.year - starts.dt.year) * 12 + (m.month - starts.dt.month)
    rows.append(pd.DataFrame({
        "month": m,
        "plan": at_risk["plan"].values,
        "country": at_risk["country"].values,
        "device": at_risk["device_type"].values,
        "tenure": pd.cut(tenure_months, [0, 6, 12, 24, 1e9],
                         labels=TENURE_BANDS, right=False).astype(str).values,
        "batch_start": at_risk["start"].isin(BATCH_DAYS).values,
        "churned": (at_risk["end"].notna() & (at_risk["end"] <= m_end)).values,
    }))
panel = pd.concat(rows, ignore_index=True)


def window(m):
    if m in PRE:
        return "pre"
    if m in POST:
        return "post"
    if m in PRE_LY:
        return "pre_last_year"
    if m in POST_LY:
        return "post_last_year"
    return None


panel["window"] = panel["month"].map(window)

# --- Monthly churn by plan ---------------------------------------------------
monthly = (panel.groupby(["month", "plan"])
           .agg(at_risk=("churned", "size"), churned=("churned", "sum")).reset_index())
monthly["churn_rate"] = monthly["churned"] / monthly["at_risk"]
out = monthly.copy()
out["month"] = out["month"].astype(str)
out.round(5).to_csv(RUN / "data/monthly_churn_by_plan.csv", index=False)


def pooled(df):
    g = df.agg(at_risk=("churned", "size"), churned=("churned", "sum"))
    return g


def rate(df):
    return df["churned"].sum() / len(df) if len(df) else float("nan")


# --- Headline: before vs after, monthly vs annual ----------------------------
head = []
for plan in ["monthly", "annual"]:
    p = panel[panel["plan"] == plan]
    r = {w: rate(p[p["window"] == w]) for w in ["pre", "post", "pre_last_year", "post_last_year"]}
    head.append({"plan": plan,
                 "churn_pre": r["pre"], "churn_post": r["post"],
                 "change_pp": (r["post"] - r["pre"]) * 100,
                 "change_relative": r["post"] / r["pre"] - 1,
                 "churn_pre_last_year": r["pre_last_year"],
                 "churn_post_last_year": r["post_last_year"],
                 "change_last_year_pp": (r["post_last_year"] - r["pre_last_year"]) * 100,
                 "subscriber_months_pre": int((p["window"] == "pre").sum()),
                 "subscriber_months_post": int((p["window"] == "post").sum())})
head = pd.DataFrame(head).set_index("plan")
did_pp = head.loc["monthly", "change_pp"] - head.loc["annual", "change_pp"]
head.round(5).to_csv(RUN / "data/headline_churn.csv")

# Batch check: monthly-plan churn without subscribers from the two batch start days.
nb = panel[(panel["plan"] == "monthly") & ~panel["batch_start"]]
nb_pre, nb_post = rate(nb[nb["window"] == "pre"]), rate(nb[nb["window"] == "post"])
pd.DataFrame([{"churn_pre": nb_pre, "churn_post": nb_post,
               "change_pp": (nb_post - nb_pre) * 100}]).round(5).to_csv(
    RUN / "data/headline_without_batch_starts.csv", index=False)

# --- For whom: segments of the monthly plan -----------------------------------
mp = panel[(panel["plan"] == "monthly") & panel["window"].isin(["pre", "post"])]
seg_rows = []
for dim in ["country", "device", "tenure"]:
    for val, g in mp.groupby(dim):
        pre, post = g[g["window"] == "pre"], g[g["window"] == "post"]
        seg_rows.append({"dimension": dim, "segment": val,
                         "subscriber_months_pre": len(pre), "subscriber_months_post": len(post),
                         "churned_post": int(post["churned"].sum()),
                         "churn_pre": rate(pre), "churn_post": rate(post),
                         "change_pp": (rate(post) - rate(pre)) * 100,
                         "change_relative": rate(post) / rate(pre) - 1})
segments = pd.DataFrame(seg_rows)
segments.round(5).to_csv(RUN / "data/monthly_plan_churn_by_segment.csv", index=False)

total_post_churned = int(mp[mp["window"] == "post"]["churned"].sum())
for dim in ["country", "device", "tenure"]:
    s = checks.parts_sum_to_total(segments.loc[segments["dimension"] == dim, "churned_post"],
                                  total_post_churned)
    print(f"CHECK parts_sum_to_total (post churners by {dim}):", s["summary"])

# Tenure-mix check: overall change if the post window had the pre window's tenure mix.
ten = segments[segments["dimension"] == "tenure"].set_index("segment")
mix_pre = ten["subscriber_months_pre"] / ten["subscriber_months_pre"].sum()
mix_post = ten["subscriber_months_post"] / ten["subscriber_months_post"].sum()
post_at_pre_mix = float((ten["churn_post"] * mix_pre).sum())
mix_adjusted_change_pp = (post_at_pre_mix - head.loc["monthly", "churn_pre"]) * 100
pd.DataFrame({"share_pre": mix_pre, "share_post": mix_post}).round(4).to_csv(
    RUN / "data/monthly_plan_tenure_mix.csv")

# --- Review finding 1: did the increase pay for itself? ------------------------
# Rough steady state: expected revenue per subscriber = monthly price / monthly churn.
# It assumes churn stays at each window's average and ignores discounting.
PRICE = {"pre": 10.0, "post": 12.0}
rev = pd.DataFrame({
    "window": ["pre", "post"],
    "price_usd": [PRICE["pre"], PRICE["post"]],
    "monthly_churn": [head.loc["monthly", "churn_pre"], head.loc["monthly", "churn_post"]],
})
rev["expected_months"] = 1 / rev["monthly_churn"]
rev["expected_revenue_usd"] = rev["price_usd"] * rev["expected_months"]
rev.round(4).to_csv(RUN / "data/revenue_per_subscriber.csv", index=False)
rev_change = rev.loc[1, "expected_revenue_usd"] / rev.loc[0, "expected_revenue_usd"] - 1

# --- Review finding 2: joined before vs after the increase ---------------------
# 60-day churn of new monthly-plan subscribers, for starts whose 60 days have closed.
PRICE_DAY = pd.Timestamp("2026-03-01")
mstarts = subs[subs["plan"] == "monthly"].copy()
mstarts = mstarts[(mstarts["start"] >= pd.Timestamp("2025-10-01"))
                  & (mstarts["start"] <= AS_OF - pd.Timedelta(days=60))]
mstarts["cohort"] = (mstarts["start"] >= PRICE_DAY).map(
    {False: "joined Oct 2025 to Feb 2026 at $10", True: "joined Mar to Jul 2026 at $12"})
mstarts["left_60d"] = mstarts["end"].notna() & (mstarts["end"] <= mstarts["start"] + pd.Timedelta(days=60))
early = (mstarts.groupby("cohort")
         .agg(subscribers=("left_60d", "size"), left_60d=("left_60d", "sum")).reset_index())
early["churn_60d"] = early["left_60d"] / early["subscribers"]
early.round(4).to_csv(RUN / "data/early_churn_by_join_cohort.csv", index=False)
early = early.sort_values("cohort", key=lambda c: c.str.contains(r"\$12"))  # $10 cohort first
e = early.set_index("cohort")["churn_60d"]
e_before = e["joined Oct 2025 to Feb 2026 at $10"]
e_after = e["joined Mar to Jul 2026 at $12"]

# --- Charts --------------------------------------------------------------------
pivot = monthly.pivot(index="month", columns="plan", values="churn_rate")
x = [str(m) for m in pivot.index]
fig = charts.line(
    x, {"Monthly plan": (pivot["monthly"] * 100).round(2).tolist(),
        "Annual plan": (pivot["annual"] * 100).round(2).tolist()},
    title=(f"Monthly-plan churn {'rose' if head.loc['monthly', 'change_pp'] > 0 else 'fell'} "
           f"{abs(head.loc['monthly', 'change_pp']):.1f} pp after the March 2026 increase; "
           f"annual held near {head.loc['annual', 'churn_post']:.1%}"),
    highlight="Monthly plan", ylabel="Share of subscribers who left in the month (%)",
    source="Source: subscriptions, paid plans, closed months 2024-09 to 2026-08",
)
ax = fig.axes[0]
ax.axvline(x.index("2026-03"), color="#B0B0B0", linestyle="--", linewidth=1)
ax.set_xticks(range(0, len(x), 2))
ax.set_xticklabels(x[::2], rotation=90)
charts.save(fig, RUN / "charts/churn_by_plan.png")

seg_plot = segments.sort_values("change_pp", ascending=False)
labels = [f"{d}: {s}" for d, s in zip(seg_plot["dimension"], seg_plot["segment"])]
top = labels[0]
fig = charts.bar(
    labels, (seg_plot["change_pp"]).round(2).tolist(),
    title=(f"The rise in monthly-plan churn was largest for {seg_plot.iloc[0]['segment']} "
           f"({seg_plot.iloc[0]['change_pp']:+.1f} pp)"),
    highlight=top, ylabel=None, horizontal=True,
    source="Change in monthly churn, Mar to Aug 2026 vs Sep 2025 to Feb 2026, percentage points",
)
# The helper labels bars as whole numbers; relabel with one decimal so +5.6 pp is not shown as 6.
ax = fig.axes[0]
for t in list(ax.texts):
    t.remove()
ax.bar_label(ax.containers[0], fmt="{:+.1f} pp", padding=3, color="#333333")
charts.save(fig, RUN / "charts/churn_change_by_segment.png")

fig = charts.bar(
    early["cohort"].tolist(), (early["churn_60d"] * 100).round(1).tolist(),
    title=(f"Subscribers who joined at \\$12 left within 60 days {e_after / e_before:.1f} times "
           f"as often as those who joined at \\$10"),
    highlight="joined Mar to Jul 2026 at $12", ylabel="Left within 60 days (%)",
    source="Source: subscriptions, monthly plan, starts Oct 2025 to Jul 2026 with 60 days closed",
)
ax = fig.axes[0]
for t in list(ax.texts):
    t.remove()
ax.bar_label(ax.containers[0], fmt="{:.1f}%", padding=3, color="#333333")
charts.save(fig, RUN / "charts/early_churn_by_join_cohort.png")

# --- Print ---------------------------------------------------------------------
print()
print("Windows: before = 2025-09 to 2026-02, after = 2026-03 to 2026-08 "
      "(before includes the September 2025 spike month).")
for plan, r in head.iterrows():
    print(f"{plan} plan churn per month: {r['churn_pre']:.2%} before vs {r['churn_post']:.2%} after "
          f"({r['change_pp']:+.2f} pp, {r['change_relative']:+.1%} relative); "
          f"same windows a year earlier {r['churn_pre_last_year']:.2%} vs "
          f"{r['churn_post_last_year']:.2%} ({r['change_last_year_pp']:+.2f} pp); "
          f"subscriber-months {r['subscriber_months_pre']:,} / {r['subscriber_months_post']:,}")
print(f"Difference-in-differences (monthly change minus annual change): {did_pp:+.2f} pp")
print(f"Monthly plan without 2025-09-17 and 2026-07-30 batch starts: {nb_pre:.2%} before vs "
      f"{nb_post:.2%} after ({(nb_post - nb_pre) * 100:+.2f} pp)")
print(f"Monthly plan, post churn at the pre tenure mix: {post_at_pre_mix:.2%} "
      f"({mix_adjusted_change_pp:+.2f} pp vs before)")
print(f"Expected revenue per monthly subscriber (price / monthly churn): "
      f"${rev.loc[0, 'expected_revenue_usd']:,.0f} at $10 before vs "
      f"${rev.loc[1, 'expected_revenue_usd']:,.0f} at $12 after ({rev_change:+.1%} relative); "
      f"expected lifetime {rev.loc[0, 'expected_months']:.1f} vs {rev.loc[1, 'expected_months']:.1f} months")
for c, r in early.set_index("cohort").iterrows():
    print(f"60-day churn, {c}: {r['churn_60d']:.1%} of {int(r['subscribers']):,}")
print(f"  joined at $12 vs at $10: {(e_after - e_before) * 100:+.1f} pp, "
      f"{e_after / e_before - 1:+.1%} relative")
print("Monthly plan by segment (before -> after, change):")
for _, r in segments.iterrows():
    print(f"  {r['dimension']}={r['segment']}: {r['churn_pre']:.2%} -> {r['churn_post']:.2%} "
          f"({r['change_pp']:+.2f} pp, {r['change_relative']:+.1%} relative; "
          f"n after {r['subscriber_months_post']:,})")
