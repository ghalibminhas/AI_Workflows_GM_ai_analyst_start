# Frame: Did the March 2026 price increase hurt retention, and for whom?

## Question
Did the March 2026 price increase hurt retention, and for whom?
Measurable: did the monthly churn rate of paying monthly subscribers rise after the price went from $10 to $12 in March 2026, compared with the months before it and with annual subscribers (whose price did not change), and which segments (country, device, tenure) moved most, using closed months up to 2026-09-24?

## Decision
Whether to roll back part of the increase for some customers.

## Audience
Head of growth.

## What would change the decision
A clear rise in monthly-plan churn after March 2026, concentrated in specific segments and not seen in annual subscribers, points to a targeted rollback for those segments. No rise, or a rise that annual subscribers show too, points to keeping the price as it is.

## Tables likely involved
- subscriptions: plan, start and end dates and status, to measure churn of monthly subscribers before and after March 2026, with annual as a comparison.
- payments: the amount each subscriber paid, to confirm when $12 took effect and who was charged it.
- users: country and device, to find for whom churn moved.

Beam has no record of why a subscriber left, so churn can be linked to the price change only by timing and comparison, not by stated reason.

## Quirks that apply
- Monthly price change: the $10 to $12 change in March 2026 is the event under study; payments before and after differ for that reason.
- Free plans never end: free subscriptions are excluded from every churn calculation.
- Future end dates: a canceled subscription whose end date is after 2026-09-24 is still active and is not counted as churned yet.
- Future start dates: subscriptions that start after 2026-09-24 are excluded.
- One subscription row per user: the table holds each user's current plan only, so a user who switched from monthly to annual, or resubscribed, is not visible.
- End date tracks status: churn is a canceled or expired row with an end date on or before 2026-09-24.
- September 2025 spike: a large signup cohort joined then; tenure mix after March 2026 differs from before, so compare by tenure, and name the anomaly if it enters a comparison.
- Timestamps everywhere: compare on dates, not timestamps.
