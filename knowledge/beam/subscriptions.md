# subscriptions

Grain (a guess from the data, confirm it): one row per subscription_id. 30,747 rows.

## Columns

| Name | Type | Null rate | Distinct |
| --- | --- | --- | --- |
| subscription_id | int64 | 0.00% | 30,747 |
| user_id | int64 | 0.00% | 30,747 |
| plan | object | 0.00% | 3 |
| start_date | datetime64[ns] | 0.00% | 9,584 |
| end_date | datetime64[ns] | 87.90% | 1,789 |
| status | object | 0.00% | 3 |

## Date ranges

- `start_date`: 2022-01-11T00:00:00 to 2026-10-04T17:15:33
- `end_date`: 2022-03-07T00:00:00 to 2026-11-11T18:47:46

## Low-cardinality values

- `plan`: free (18,234), monthly (9,376), annual (3,137)
- `status`: active (27,028), expired (2,929), canceled (790)

Grain in plain words (inferred): one row per subscription, and also one row per user (`user_id` is unique), so the table holds each user's current plan, not a history of plan changes.

## Meaning

- `subscription_id`: unique id of the subscription (inferred).
- `user_id`: the user it belongs to; every value exists in `users` (inferred).
- `plan`: free, monthly or annual (inferred).
- `start_date`: when the subscription started. Values after 2026-09-24 are scheduled starts; see the future start dates quirk (inferred).
- `end_date`: when the subscription ended or will end. It is empty for every active subscription and set for every canceled or expired one. Free plans never have one; see the free plans quirk. Values after 2026-09-24 are scheduled cancellations, still active today; see the future end dates quirk (inferred).
- `status`: active, canceled or expired. "canceled" with a future `end_date` is a scheduled cancellation that is still active on 2026-09-24 (inferred). Ended subscriptions are labelled expired for end dates up to July 2026 and canceled from August 2026; see the status label switch quirk.

Tenure (confirmed, see corrections.md 2026-12-26): Beam cuts tenure into four bands and no others, measured in calendar months from `start_date` to the start of the period being analysed:
- under 6 months
- 6 to 12 months
- 12 to 24 months
- over 24 months (exactly 24 months falls here)

