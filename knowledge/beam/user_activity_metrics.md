# user_activity_metrics

Grain (a guess from the data, confirm it): no id column found. 998 rows.

## Columns

| Name | Type | Null rate | Distinct |
| --- | --- | --- | --- |
| date | datetime64[ns] | 0.00% | 998 |
| dau | int64 | 0.00% | 842 |
| wau | int64 | 0.00% | 950 |
| mau | int64 | 0.00% | 985 |

## Date ranges

- `date`: 2024-01-01T00:00:00 to 2026-09-24T00:00:00

## Low-cardinality values

- None

Grain in plain words (inferred): one row per calendar day, 2024-01-01 to 2026-09-24, with no missing days (998 distinct dates over a 998-day range).

## Meaning

- `date`: the calendar day the counts describe (inferred).
- `dau`: distinct users active on that day (inferred).
- `wau`: distinct users active in the 7 days ending that day (inferred).
- `mau`: distinct users active in the 30 days ending that day (inferred). The daily-to-monthly ratio (dau / mau) falls from about .25 to about .21 at the September 2025 spike; see the September 2025 spike quirk.

These are company-wide totals: the table has no user, plan or country column, so engagement cannot be split by segment from this table alone (inferred). Data starts in 2024, two years after the first signups in `users`.

