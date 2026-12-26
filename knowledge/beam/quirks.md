# Beam data quirks

Things we know about our own tables. Check this list before reading a number as a finding.

- **Monthly price change.** The monthly plan price rose from $10 to $12 in March 2026. Monthly payments before and after that point differ for that reason, not because of a data problem.
- **Trials mature late.** Trials launched on 2026-08-01 and last 14 days. A trial's outcome is only known once it matures, so recent trials show `outcome` empty. Those are still open and must not be counted as failures.
- **Free plans never end.** Rows with `subscriptions.plan = 'free'` have no `end_date`. Exclude them from any churn or retention calculation.
- **Future end dates.** `subscriptions.end_date` can be in the future for scheduled cancellations. A subscription with a future end date is still active today.
- **Future start dates.** A few subscriptions have a `start_date` after today: they are scheduled starts, mostly trials that will convert when they mature. Exclude rows that start after the analysis date from any count of what has happened.
- **September 2025 spike.** September 2025 shows a signup spike of roughly five times a normal month, with a matching jump in the active base and in monthly actives. The daily-to-monthly active ratio falls from about .25 to about .21 at that point. Treat it as a known anomaly and say so whenever it enters a comparison.
- **Timestamps everywhere.** Dates in the exports are timestamps. Many `users.signup_date` and subscription dates carry midnight times, others carry real times; compare on dates, not on timestamps, unless the time of day matters.
- **One subscription row per user.** `subscriptions.user_id` is unique: 30,747 rows, 30,747 users. 418 users in `users` have no subscription row.
- **Activity is company-wide totals.** `user_activity_metrics` has only `date`, `dau`, `wau` and `mau`, one row per day from 2024-01-01 to 2026-09-24, with no user, plan, country or device column.
- **End date tracks status.** `subscriptions.end_date` is empty for every `active` row and filled for every `canceled` and `expired` row.
- **Price change hit everyone at once.** Every monthly payment before 2026-03-01 is $10 and every one from 2026-03-01 is $12, with no exceptions. Annual payments are $100 throughout.
- **Payments start in 2025.** `payments` covers 2025-01-01 to 2026-09-24 only; subscriptions go back to 2022.
- **Status label switch.** Ended subscriptions are labelled `expired` for end dates up to July 2026 and `canceled` from August 2026, with no overlap in any month. It is a labelling change, not a new kind of exit; never compare `expired` and `canceled` across that point.
- **Batch starts and trial conversions.** Subscription starts include one-day batches on 2025-09-17 (3,377 starts) and 2026-07-30 (1,052), against a median of 13 a day, and paid starts from trial conversions from mid August 2026 (first conversions in the week of 2026-08-10; a converted trial's subscription starts on the day the trial ends). Name them in any signup trend.
