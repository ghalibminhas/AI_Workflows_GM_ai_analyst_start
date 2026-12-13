# Review: Did the March 2026 price increase hurt retention, and for whom?

**Verdict:** Think on it

The mechanics hold and the main result is robust: monthly-plan churn rose +3.03 pp while annual churn did not move, with no matching rise a year earlier. But the brief would leave the head of growth without the two things the rollback decision turns on: whether the increase paid for itself, and the sharpest answer to "for whom".

## Findings
1. **Reasoning: the work does not say whether the increase paid for itself** (analysis.py headline block)
   Why it matters: the decision is a rollback, and a 20% price rise against churn that more than doubled is a revenue question. At a rough steady state (price divided by monthly churn), expected revenue per monthly subscriber is $451 before vs $228 after (-49.3% relative), which would argue for a rollback rather than against one.
   Fix: compute expected revenue per subscriber at each price in the script and name its assumption (small change).
   Changed after review: the script now saves `data/revenue_per_subscriber.csv`: $451 at $10 vs $228 at $12 (-49.3% relative), expected lifetime 45.1 vs 19.0 months, assumption stated in the code.
2. **Reasoning: "for whom" misses the sharpest split, subscribers who joined at $12** (analysis.py segment block, tenure split)
   Why it matters: monthly-plan subscribers who joined on or after 2026-03-01 lost 16.5% within 60 days, against 4.2% for those who joined from October 2025 to February 2026. The tenure split mixes the two groups, and a rollback aimed at new customers is a different action from one aimed at existing ones.
   Fix: split monthly-plan churn by joined before or after 2026-03-01 (small change).
   Changed after review: the script now saves `data/early_churn_by_join_cohort.csv` and `charts/early_churn_by_join_cohort.png`: 16.5% of 958 who joined at $12 left within 60 days vs 4.2% of 859 who joined at $10 (+12.3 pp).
3. **Mechanics: subscribers are not at risk in the month they start** (analysis.py, at-risk filter `start < m_start`)
   Why it matters: anyone who joins and leaves within the same calendar month is never counted. With fast early churn after March, this understates the post-increase churn, most for new joiners, so the headline rise is a lower bound.
   Fix: name it as a lower bound in the brief; counting start-month leavers changes the churn definition, so leave it for a rework (label now).
   Changed after review: nothing in the script; carried into the brief as not verified.

## Checked
- Script reruns clean; headline churn in `data/headline_churn.csv` matches the printed output (monthly 2.22% to 5.25%, annual 0.52% to 0.52%).
- Filters: 18,234 free subscriptions and 582 paid subscriptions starting after 2026-09-24 are excluded; scheduled cancellations after 2026-09-24 count as active.
- Date boundaries: September 2026 is partial and outside the windows; all windows are closed months.
- Join: subscriptions to users kept 11,931 of 11,931 rows; leavers to their last payment did not fan out.
- Parts sum to total: post-increase churners by country, device and tenure each add back to 1,697.
- Control and placebo: annual churn moved -0.00 pp; the same windows a year earlier moved -0.11 pp for the monthly plan.
- Tenure mix: at the pre-increase tenure mix, the rise is +3.39 pp, so mix does not explain it.
- Exposure: 86.3% of monthly-plan leavers from March to August 2026 last paid $12.
- Leaver status: before the increase 100.0% of monthly-plan leavers expired; after it, 20.7% canceled, a kind of exit that did not appear before.
- Base and signups: monthly subscribers at risk held level (5,382 in February vs 5,402 in August 2026) because monthly-plan starts rose from 172 to 267 a month (+55.3% relative).

## Not checked
- Why subscribers left; Beam records no cancellation reason, so the link to price rests on timing and comparison.
- Plan switches: the table holds each user's current plan only, so a monthly subscriber who moved to annual or free is not visible.
- Whether the rise in monthly-plan signups after March 2026 is linked to the price change or to something else, such as a campaign.
- Subscribers who join and leave within the same calendar month (finding 3).
- Payment history before 2025.
