# users

Grain (a guess from the data, confirm it): one row per user_id. 31,165 rows.

## Columns

| Name | Type | Null rate | Distinct |
| --- | --- | --- | --- |
| user_id | int64 | 0.00% | 31,165 |
| signup_date | datetime64[ns] | 0.00% | 12,512 |
| country | object | 0.00% | 4 |
| device_type | object | 0.00% | 3 |

## Date ranges

- `signup_date`: 2022-01-01T00:00:00 to 2026-09-24T22:59:05

## Low-cardinality values

- `country`: US (12,472), Rest (6,270), India (6,238), EU (6,185)
- `device_type`: Web (10,466), Android (10,363), iOS (10,336)

Grain in plain words (inferred): one row per user who signed up, 2022-01-01 to 2026-09-24.

## Meaning

- `user_id`: unique id of a Beam user (inferred).
- `signup_date`: when the user signed up. Some carry midnight times, others real times; see the timestamps quirk (inferred).
- `country`: the user's market, grouped into US, India, EU and Rest (inferred).
- `device_type`: the device the user signed up on, Web, Android or iOS (inferred).

418 users have no row in `subscriptions` (inferred: they signed up but never started any plan, not even free).

