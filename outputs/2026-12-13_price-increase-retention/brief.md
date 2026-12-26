# Did the March 2026 price increase hurt retention, and for whom?

For the head of growth · Data to 2026-09-24 · Review verdict: Think on it

## Objective
Did raising the monthly plan from $10 to $12 on 2026-03-01 make more subscribers leave, and which subscribers? The answer informs one decision: whether to roll back part of the increase for some customers.

## Key Takeaways
- Yes, the increase hurt retention. Monthly-plan churn rose from 2.22% a month (September 2025 to February 2026) to 5.25% (March to August 2026), up 3.03 percentage points, while annual subscribers, whose price did not change, held at 0.52% and 0.51%.
- New subscribers were hit hardest, but long-standing ones reacted too. Subscribers who joined at $12 left within 60 days 16.5% of the time, against 4.2% for those who joined at $10, up 12.3 percentage points; churn for subscribers of over 24 months rose from 0.88% to 3.64%, up 2.76 percentage points, while 12 to 24 months rose least, up 1.11 percentage points.
- On a rough estimate, the increase did not pay for itself. Expected revenue per monthly subscriber fell from $451 at $10 to $228 at $12 (down 49.3% relative), because expected time on the plan fell from 45.1 to 19.0 months.

## Recommendations
- Roll back the price for new monthly subscribers first, for example $10 for their first months: they show the sharpest response, and the decision rule set for this question (a rise concentrated in a segment, not seen in annual subscribers) is met most clearly there.
- Do not stop at new subscribers: test $10 with a random share of subscribers of over 24 months and compare their churn with the rest for two to three months, since their churn more than quadrupled in relative terms.
- Keep $12 for any group where the test shows churn at $10 does not fall back toward its level before the increase (2.22% for the monthly plan overall).

## Analysis

### Monthly-plan churn more than doubled from April 2026, while annual-plan churn did not move.
![Monthly churn rate for the monthly and annual plans, September 2024 to August 2026, with March 2026 marked](charts/churn_by_plan.png)

Monthly-plan churn was 2.22% a month in the six months before the increase and 5.25% in the six months after it, up 3.03 percentage points (up 136.8% relative). Annual-plan churn was 0.52% and 0.51%, so the rise net of the annual plan is 3.04 percentage points. The same six-month windows a year earlier show no such rise for the monthly plan (0.95% and 0.84%, down 0.11 percentage points). The jump arrives in April 2026, the month after the first $12 charge. The before window includes the known September 2025 signup spike, and both windows hold one-day batch starts (2025-09-17 and 2026-07-30); without those subscribers, churn goes from 1.88% to 4.84%, up 2.96 percentage points. Source: `data/headline_churn.csv`, `data/headline_without_batch_starts.csv`, `data/monthly_churn_by_plan.csv`.

### Churn rose in every segment, most for subscribers in their first year and least for those of 12 to 24 months.
![Change in monthly-plan churn by tenure, country and device, after vs before the increase](charts/churn_change_by_segment.png)

By tenure, churn rose 5.42 percentage points for subscribers under 6 months (3.29% to 8.71%), 4.14 for 6 to 12 months (3.46% to 7.61%), 1.11 for 12 to 24 months (1.32% to 2.43%) and 2.76 for over 24 months (0.88% to 3.64%, up 313.6% relative). By country, the rise was 3.63 points in the EU, 3.61 in India, 3.29 in the rest of the world and 2.34 in the US. By device, it was 3.58 points on Web, 3.48 on Android and 2.17 on iOS. Holding the tenure mix at its level before the increase, the overall rise is 3.43 percentage points, so a shift toward newer subscribers does not explain it. Source: `data/monthly_plan_churn_by_segment.csv`.

### Subscribers who joined at $12 left within 60 days nearly four times as often as those who joined at $10.
![Share of new monthly-plan subscribers who left within 60 days, by whether they joined at $10 or $12](charts/early_churn_by_join_cohort.png)

Of 958 monthly-plan subscribers who joined from March to July 2026 at $12, 16.5% left within 60 days. Of 859 who joined from October 2025 to February 2026 at $10, 4.2% did, a gap of 12.3 percentage points (up 293.5% relative). Neither group contains a batch start or a trial conversion. Source: `data/early_churn_by_join_cohort.csv`.

## Checks

### Verified
- The script reruns clean, and the headline churn in the saved tables matches its printed output.
- Tenure uses Beam's four bands, in calendar months from the start date: under 6, 6 to 12, 12 to 24 and over 24 months.
- Free subscriptions (18,234) and paid subscriptions starting after 2026-09-24 (582) are left out; cancellations scheduled after 2026-09-24 count as still active.
- All comparison windows are closed months; the partial September 2026 is outside them.
- Joining subscriptions to users kept 11,931 of 11,931 rows without duplicating any; joining leavers to their last payment did not duplicate any either.
- Leavers after the increase by country, device and tenure each add back to the total of 1,697.
- Annual subscribers, whose price did not change, show no rise (0.52% to 0.51%), and the monthly plan showed no rise over the same months a year earlier (down 0.11 percentage points).
- Leaving out the one-day batch starts barely changes the rise (2.96 against 3.03 percentage points).
- 86.3% of monthly-plan leavers from March to August 2026 last paid $12, so most had been charged the new price.
- Churn counts every ended subscription whatever its status label, so the switch from "expired" to "canceled" for end dates from August 2026, a labelling change, affects no number here.
- Monthly subscribers held level (5,382 in February vs 5,402 in August 2026). Signups did not grow underneath: without 302 batch starts and 590 trial conversions, monthly-plan signups were 172 a month before the increase and 174 after (up 1.3% relative), so the base held only because of those one-off additions.

### Not verified
- Why subscribers left; Beam records no cancellation reason, so the link to price rests on timing and comparison.
- Plan switches: each user's current plan is all the data holds, so a monthly subscriber who moved to annual or free is not visible.
- Not fixed after review: subscribers who join and leave within the same calendar month are not counted, so the churn after the increase, especially for new subscribers, is a lower bound.
- Payment history before 2025.
- How the subscribers who converted from trials from August 2026 will churn; it is too early to tell.
- The revenue estimate assumes churn stays at each period's average and ignores discounting; it shows direction, not a forecast.

## How this was made
Tables: `subscriptions`, `users`, `payments` and `trials`, from `data/`. Script: `outputs/2026-12-13_price-increase-retention/analysis.py`, reviewed in `review.md` with checks in `review_checks.py`.
Rerun from the repo root with `poetry run python outputs/2026-12-13_price-increase-retention/analysis.py`.
