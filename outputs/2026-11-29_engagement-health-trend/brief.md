# How is engagement trending?

For the product lead · Data to 2026-09-24 · Review verdict: Think on it

## Objective
How has engagement at Beam moved over the closed months up to August 2026? The answer informs one decision: keep the current product roadmap, or reprioritise toward retention work.

## Key Takeaways
- More people use Beam, but only because more people signed up. Monthly active users averaged 24,412 in August 2026, up 28.2% relative on October 2025, while the active subscription base grew 27.8% relative over the same months.
- Use per subscriber has held steady since the September 2025 spike. Stickiness (daily users as a share of monthly users) was 0.205 in August 2026 against 0.209 in October 2025, down 0.4 percentage points, and up 0.4 percentage points on May to July 2026.
- Engagement is lower than before the spike, and this analysis cannot say which users it comes from. Stickiness is 4.8 percentage points below August 2025 (0.253), a step that happened in the month of the known September 2025 signup anomaly; Beam's activity data has company-wide totals only.

## Recommendations
- Keep the current roadmap. By the rule set for this decision, actives are rising and stickiness is steady over recent closed months rather than still sliding.
- Watch stickiness monthly, and revisit the decision if it falls below its post-spike low of 0.201 or keeps falling for three months in a row.
- Before any retention push, get user-level activity data, so the lower engagement since September 2025 can be traced to new or older users, and confirm how Beam counts an active user.

## Analysis

### Monthly actives grew in step with the subscriber base, while daily actives grew more slowly.
![Active base, monthly actives and daily actives by month, February 2024 to August 2026](charts/active_users_trend.png)

Monthly active users averaged 24,412 in August 2026, against 19,041 in October 2025 (+28.2% relative) and 15,107 in August 2025 (+61.6% relative, a comparison that crosses the September 2025 anomaly). The active subscription base grew almost exactly as fast: 24,618 against 19,258 in October 2025 (+27.8% relative). Daily active users rose to 5,015 from 3,986 in October 2025 (+25.8% relative), so daily users per subscriber moved from 0.207 to 0.204, down 0.3 percentage points. Source: `data/headline.csv`.

### Stickiness stepped down at the September 2025 spike and has held near 0.20 since.
![Daily actives as a share of monthly actives by month, February 2024 to August 2026](charts/stickiness_trend.png)

Before the spike, stickiness averaged 0.254; after it, 0.206 (spike month left out of both). In August 2026 it was 0.205, against 0.209 in October 2025 (-0.4 percentage points) and 0.201 across May to July 2026 (+0.4 percentage points). Against August 2025 (0.253) it is down 4.8 percentage points, but that comparison crosses the September 2025 anomaly. Source: `data/headline.csv` and `data/engagement_by_period.csv`.

## Checks

### Verified
- The script reruns clean and prints the same headline numbers as the saved tables.
- September 2026 is a partial month (data ends on the 24th) and is left out; January 2024 is left out because monthly actives need 30 days of history; 1,549 subscriptions that start after 2026-09-24 are excluded.
- The activity data has one row per day with no gaps: 998 rows over 998 days.
- Joining monthly activity to the month-end subscriber base kept 31 of 31 months without duplicating any.
- The August 2026 subscriber base by plan (16,617 free, 5,370 monthly, 2,631 annual) adds back to the total of 24,618.
- Monthly actives never exceed the subscriber base (0.873 to 0.992 of it across 31 months) and are 0.824 to 0.907 of all users who ever signed up.
- September 2025 signups were 5.0 times the prior 12-month average, matching the known anomaly.
- Two ways of computing stickiness agree (0.2054 for August 2026).

### Not verified
- How Beam defines an active user for daily, weekly and monthly actives; monthly actives at 0.99 of the subscriber base suggests almost every subscriber counts as monthly active.
- Engagement by plan, cohort, country or device; the activity data holds totals only.
- Depth of engagement (sessions, time spent, content consumed); Beam has no session-level data.
- Whether the September 2025 spike users are real users or a data or campaign artifact.
- Not fixed after review: which users the lower stickiness comes from. The spike cohort's plan mix (59% free, 31% monthly, 10% annual) matches earlier signups and 81.9% of it is still active, so plan mix does not explain the drop, but nothing finer can be tested with this data.

## How this was made
Tables: `user_activity_metrics`, `subscriptions` and `users`, from `data/`. Script: `outputs/2026-11-29_engagement-health-trend/analysis.py`, reviewed in `review.md`.
Rerun from the repo root with `poetry run python outputs/2026-11-29_engagement-health-trend/analysis.py`.
