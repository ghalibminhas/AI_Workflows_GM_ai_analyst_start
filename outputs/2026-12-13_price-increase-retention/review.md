# Review: Did the March 2026 price increase hurt retention, and for whom?

**Verdict:** Think on it

Second review, 2026-12-26, after the script was rerun with Beam's four tenure bands (corrections.md, 2026-12-26) and checked against two new quirks: the status label switch and the batch starts. The mechanics hold and the headline is robust: monthly-plan churn rose +3.03 pp while annual did not move, and +2.96 pp without the batch starts. Two points could still change how the answer reads.

## Findings
1. **Reasoning: long-standing subscribers reacted too, so "new subscribers only" understates who was hit** (`data/monthly_plan_churn_by_segment.csv`, tenure rows)
   Why it matters: churn for subscribers of over 24 months rose from 0.88% to 3.64% (+2.76 pp, +313.6% relative), the largest relative rise of any band, while 12 to 24 months rose least (+1.11 pp). A rollback aimed only at new subscribers would leave the most loyal group, which is the slowest to recover, at the higher price.
   Fix: state both groups in the takeaways and recommendations (label, small change in the brief only).
2. **Mechanics: subscribers are not at risk in the month they start** (analysis.py, at-risk filter `start < m_start`)
   Why it matters: anyone who joins and leaves within the same calendar month is never counted, so post-increase churn, most of all for new joiners, is a lower bound.
   Fix: name it as a lower bound in the brief; counting start-month leavers changes the churn definition, so leave it for a rework (label now).

## Checked
- Script reruns clean; headline churn in `data/headline_churn.csv` matches the printed output (monthly 2.22% to 5.25%, annual 0.52% to 0.51%).
- Tenure uses Beam's four bands, in calendar months from start to the start of each month: under 6, 6 to 12, 12 to 24, over 24.
- Filters: 18,234 free subscriptions and 582 paid subscriptions starting after 2026-09-24 are excluded; scheduled cancellations after 2026-09-24 count as active.
- Date boundaries: September 2026 is partial and outside the windows; all windows are closed months.
- Join: subscriptions to users kept 11,931 of 11,931 rows; leavers to their last payment did not fan out.
- Parts sum to total: post-increase churners by country, device and tenure each add back to 1,697.
- Control and placebo: annual churn moved -0.00 pp; the same windows a year earlier moved -0.11 pp for the monthly plan.
- Batch starts: without subscribers from the 2025-09-17 and 2026-07-30 batches, monthly-plan churn goes from 1.88% to 4.84% (+2.96 pp).
- Tenure mix: at the pre-increase tenure mix, the rise is +3.43 pp, so mix does not explain it.
- Exposure: 86.3% of monthly-plan leavers from March to August 2026 last paid $12.
- Status labels: churn counts every ended subscription whatever its label, and no month has both labels, so the expired-to-canceled switch in August 2026 does not affect any number.
- Early churn cohorts: starts from October 2025 to February 2026 and March to July 2026, with 60 days closed, contain neither batch day nor any trial conversion.
- Base and signups: monthly subscribers at risk held level (5,382 in February vs 5,402 in August 2026). Signups rose from 172 to 267 a month, but without the 302 batch starts and 590 trial conversions after March they were flat, 172 vs 174 (+1.3% relative).

## Not checked
- Why subscribers left; Beam records no cancellation reason, so the link to price rests on timing and comparison.
- Plan switches: the table holds each user's current plan only, so a monthly subscriber who moved to annual or free is not visible.
- Subscribers who join and leave within the same calendar month (finding 2).
- Payment history before 2025.
- Churn of the trial-converted subscribers from August 2026; too recent to judge.
