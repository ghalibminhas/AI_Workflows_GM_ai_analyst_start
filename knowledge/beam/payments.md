# payments

Grain (a guess from the data, confirm it): one row per payment_id. 100,914 rows.

## Columns

| Name | Type | Null rate | Distinct |
| --- | --- | --- | --- |
| payment_id | int64 | 0.00% | 100,914 |
| subscription_id | int64 | 0.00% | 11,122 |
| payment_date | datetime64[ns] | 0.00% | 13,232 |
| amount_usd | float64 | 0.00% | 3 |
| method | object | 0.00% | 4 |

## Date ranges

- `payment_date`: 2025-01-01T00:00:00 to 2026-09-24T23:51:30

## Low-cardinality values

- `amount_usd`: 10.0 (59,064), 12.0 (37,384), 100.0 (4,466)
- `method`: card (50,237), paypal (20,272), apple_pay (15,298), google_pay (15,107)

Grain in plain words (inferred): one row per payment charged to a paid subscription, 2025-01-01 to 2026-09-24. Every `subscription_id` exists in `subscriptions`; 11,122 subscriptions have at least one payment.

## Meaning

- `payment_id`: unique id of the payment (inferred).
- `subscription_id`: the subscription charged; monthly and annual plans only, never free (inferred).
- `payment_date`: when the payment was taken; a timestamp, see the timestamps quirk (inferred).
- `amount_usd`: the amount charged. $10 and $12 are monthly payments, $100 is annual. Every monthly payment before 2026-03-01 is $10 and every one from 2026-03-01 is $12, with no exceptions; see the monthly price change quirk. Annual stays at $100 throughout (inferred).
- `method`: how the payment was made: card, paypal, apple_pay or google_pay (inferred).

Payments start on 2025-01-01, three years after the first subscriptions, so payment history before 2025 is not available (inferred).

