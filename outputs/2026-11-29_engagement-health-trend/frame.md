# Frame: How is engagement trending?

## Question
How is engagement trending?
Measurable: how have daily, weekly and monthly active users and the daily-to-monthly active ratio (stickiness) moved over the closed months up to 2026-09-24, against the prior period and against the size of the user base?

## Decision
Decide whether engagement is healthy enough to keep the current product roadmap, or whether to reprioritise toward retention work.

## Audience
Product lead.

## What would change the decision
Stable or rising active users and a steady daily-to-monthly ratio over recent closed months points to keeping the roadmap. Falling actives, or a ratio that keeps sliding while the user base grows, points to reprioritising toward retention work.

## Tables likely involved
- user_activity_metrics: daily dau, wau and mau counts, the core engagement series.
- users: signups over time, to tell growth in actives apart from growth in the base.
- subscriptions: active base by plan, to see whether engagement differs between free and paid users.

Beam has no session-level data, so engagement can only be measured as active user counts, not as time spent or content consumed.

## Quirks that apply
- September 2025 spike: the signup spike and jump in actives, and the fall in the daily-to-monthly ratio from about .25 to about .21, sit inside any trend window that includes that month; name it whenever it enters a comparison.
- Timestamps everywhere: compare on dates, not timestamps, when bucketing activity and signups by month.
- Future start dates: exclude subscriptions starting after 2026-09-24 from any count of the active base.
- Free plans never end: if a free versus paid comparison turns into retention, exclude free plans from it.
