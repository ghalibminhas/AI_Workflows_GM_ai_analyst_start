# Did the March 2026 price increase hurt retention, and for whom?

For the head of growth · Data to 2026-09-24 · Review verdict: Think on it

## Objective
Did raising the monthly plan from $10 to $12 on 2026-03-01 make more subscribers leave, and which subscribers? The answer informs one decision: whether to roll back part of the increase for some customers.

## Key Takeaways
- Yes, the increase hurt retention. Monthly-plan churn rose from 2.22% a month (September 2025 to February 2026) to 5.25% (March to August 2026), up 3.03 percentage points, while annual subscribers, whose price did not change, held at 0.52% and 0.51%.
- It hit every segment, and new subscribers hardest. Subscribers who joined at $12 left within 60 days 16.5% of the time, against 4.2% for those who joined at $10, up 12.3 percentage points; churn rose least for subscribers of over 12 months (up 1.88 percentage points), in the US (up 2.34) and on iOS (up 2.17).
- On a rough estimate, the increase did not pay for itself. Expected revenue per monthly subscriber fell from $451 at $10 to $228 at $12 (down 49.3% relative), because expected time on the plan fell from 45.1 to 19.0 months.

## Recommendations
- Roll back the price for new monthly subscribers first, for example $10 for their first months: they show the sharpest response, and the decision rule set for this question (a rise concentrated in a segment, not seen in annual subscribers) is met most clearly there.
- Test a wider rollback before deciding on it: offer $10 to a random share of existing monthly subscribers and compare their churn with the rest for two to three months, since churn rose in every segment, including subscribers of over 12 months.
- Keep $12 for any group where the test shows churn at $10 does not fall back toward the 2.22% level of the months before the increase.

## Analysis

### Monthly-plan churn more than doubled from April 2026, while annual-plan churn did not move.
![Monthly churn rate for the monthly and annual plans, September 2024 to August 2026, with March 2026 marked](charts/churn_by_plan.png)

Monthly-plan churn was 2.22% a month in the six months before the increase and 5.25% in the six months after it, up 3.03 percentage points (up 136.8% relative). Annual-plan churn was 0.52% and 0.51%, so the rise net of the annual plan is 3.04 percentage points. The same six-month windows a year earlier show no such rise for the monthly plan (0.95% and 0.84%, down 0.11 percentage points). The jump arrives in April 2026, the month after the first $12 charge. The before window includes the known September 2025 signup spike, after which monthly-plan churn already sat higher than in early 2025. Source: `data/headline_churn.csv`, `data/monthly_churn_by_plan.csv`.

### Churn rose in every segment, most for subscribers in their first year and least for long-standing, US and iOS subscribers.
![Change in monthly-plan churn by tenure, country and device, after vs before the increase](charts/churn_change_by_segment.png)

By tenure, churn rose 5.56 percentage points for subscribers under 3 months (3.12% to 8.68%), 4.33 for 3 to 12 months (3.40% to 7.74%) and 1.88 for over 12 months (1.05% to 2.93%). By country, the rise was 3.63 points in the EU, 3.61 in India, 3.29 in the rest of the world and 2.34 in the US. By device, it was 3.58 points on Web, 3.48 on Android and 2.17 on iOS. Holding the tenure mix at its level before the increase, the overall rise is 3.39 percentage points, so a shift toward newer subscribers does not explain it. Source: `data/monthly_plan_churn_by_segment.csv`.

### Subscribers who joined at $12 left within 60 days nearly four times as often as those who joined at $10.
![Share of new monthly-plan subscribers who left within 60 days, by whether they joined at $10 or $12](charts/early_churn_by_join_cohort.png)

Of 958 monthly-plan subscribers who joined from March to July 2026 at $12, 16.5% left within 60 days. Of 859 who joined from October 2025 to February 2026 at $10, 4.2% did, a gap of 12.3 percentage points (up 293.5% relative). Source: `data/early_churn_by_join_cohort.csv`.

## Checks

### Verified
- The script reruns clean, and the headline churn in the saved tables matches its printed output.
- Free subscriptions (18,234) and paid subscriptions starting after 2026-09-24 (582) are left out; cancellations scheduled after 2026-09-24 count as still active.
- All comparison windows are closed months; the partial September 2026 is outside them.
- Joining subscriptions to users kept 11,931 of 11,931 rows without duplicating any; joining leavers to their last payment did not duplicate any either.
- Leavers after the increase by country, device and tenure each add back to the total of 1,697.
- Annual subscribers, whose price did not change, show no rise (0.52% to 0.51%), and the monthly plan showed no rise over the same months a year earlier (down 0.11 percentage points).
- 86.3% of monthly-plan leavers from March to August 2026 last paid $12, so most had been charged the new price.
- Before the increase, every monthly-plan leaver's subscription expired; after it, 20.7% canceled, a kind of exit not seen before.
- Monthly subscribers held level (5,382 in February vs 5,402 in August 2026) only because monthly-plan signups rose from 172 to 267 a month (up 55.3% relative).

### Not verified
- Why subscribers left; Beam records no cancellation reason, so the link to price rests on timing and comparison.
- Plan switches: each user's current plan is all the data holds, so a monthly subscriber who moved to annual or free is not visible.
- Whether the rise in monthly-plan signups after March 2026 is linked to the price change or to something else, such as a campaign.
- Not fixed after review: subscribers who join and leave within the same calendar month are not counted, so the churn after the increase, especially for new subscribers, is a lower bound.
- Payment history before 2025.
- The revenue estimate assumes churn stays at each period's average and ignores discounting; it shows direction, not a forecast.

## How this was made
Tables: `subscriptions`, `users` and `payments`, from `data/`. Script: `outputs/2026-12-13_price-increase-retention/analysis.py`, reviewed in `review.md` with checks in `review_checks.py`.
Rerun from the repo root with `poetry run python outputs/2026-12-13_price-increase-retention/analysis.py`.
