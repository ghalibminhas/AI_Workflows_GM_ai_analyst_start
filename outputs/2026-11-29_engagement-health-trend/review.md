# Review: How is engagement trending?

**Verdict:** Think on it

The mechanics hold: the script reruns clean, every check passes, and the numbers trace to saved tables. But the headline comparisons lean on base growth and on the known September 2025 anomaly, so they read stronger than the engagement signal underneath them.

## Findings
1. **Reasoning: the growth in actives is mostly growth in the base, not in engagement** (analysis.py headline block, `data/headline.csv`)
   Why it matters: MAU grew +61.6% relative from August 2025 to August 2026 while the active base grew +58.8% relative, so "stable or rising actives", the frame's signal for keeping the roadmap, is met by signups alone. DAU grew only +31.1% relative.
   Fix: add DAU per active subscription as a headline number with the same comparisons, and present MAU growth as base growth (small change).
   Changed after review: `dau_per_base` and the active base added to `data/headline.csv`; DAU per active subscription is 0.204 in August 2026 vs 0.207 in October 2025 (-0.3 pp); the active users chart now shows the base and its title says MAU grew with it.
2. **Reasoning: the stickiness drop is measured across the known September 2025 anomaly** (analysis.py headline block, stickiness row)
   Why it matters: the -4.8 pp change against August 2025 is the step the quirks file already records at the spike. The question for the decision is whether stickiness keeps sliding since then, and that is -0.4 pp from October 2025 to August 2026.
   Fix: make October 2025 the primary baseline for stickiness, and keep the year-ago comparison only with the anomaly named next to it (small change).
   Changed after review: every headline now leads with October 2025 as the baseline and labels the August 2025 comparison "across the anomaly"; the stickiness chart title now states the -0.4 pp drift since October 2025.
3. **Reasoning: the work cannot say who the lower stickiness comes from** (frame `## Tables likely involved`, `user_activity_metrics`)
   Why it matters: activity is company-wide, so a retention push aimed at the spike cohort or at older users cannot be targeted from this analysis. The spike cohort's plan mix (59% free, 31% monthly, 10% annual) matches earlier starts, and 81.9% of it is still active, so plan mix does not explain the drop.
   Fix: state this as a limit of the answer in the brief; splitting engagement by cohort needs user-level activity data Beam does not export (label now, rework later).
   Changed after review: nothing in the script; this stays a stated limit for the brief.

## Checked
- Script reruns clean from the repo root and prints the same headline numbers as `data/headline.csv`.
- Date boundaries: September 2026 is partial and is dropped; January 2024 is dropped as the MAU warm-up month; subscription starts after 2026-09-24 (1,549) are excluded.
- Grain: `user_activity_metrics` has 998 rows, 998 distinct dates and 998 days in range, one row per day with no gaps.
- Join: monthly activity to the month-end base kept 31 of 31 rows without fanning out.
- Parts sum to total: the August 2026 active base by plan (16,617 free, 5,370 monthly, 2,631 annual) adds back to 24,618.
- Denominator: MAU never exceeds the active base (ratio 0.873 to 0.992 across 31 months) and is 0.824 to 0.907 of all signed-up users.
- Spike: September 2025 signups were 5.0x the prior 12-month average, matching the quirk.
- Stickiness method: mean of daily ratios and ratio of monthly means agree (0.2054 for August 2026).
- `matured_only` is not used; no trial data is involved.

## Not checked
- How Beam defines an active user for `dau`, `wau` and `mau`; a reach near 0.99 suggests almost every subscriber counts as monthly active.
- Engagement by plan, cohort, country or device; the activity table holds totals only.
- Depth of engagement (sessions, time spent, content consumed); Beam has no session-level data.
- Whether the September 2025 spike users are real users or a data or campaign artifact.
