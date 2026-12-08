# Worked example: investment exposure

**Evidence status: SYNTHETIC_UNCALIBRATED. Currency: USD.**
All demonstration values and weights are supplied assumptions, not observed investment outcomes.

| Scenario | End month / status | Principal paid | All cash out | Cash received | Cash ROI to horizon | Cash-only NPV | Unrealized mark |
|---|---|---:|---:|---:|---:|---:|---:|
| weak_demand_no_follow_on | 16 / liquidated_failure | 200,000.00 | 209,800.00 | 1,176.31 | -99.44% | -208,377.53 | 0.00 |
| base_sale | 60 / sold | 250,000.00 | 273,000.00 | 719,087.00 | 163.40% | 96,158.58 | 0.00 |
| strong_sale | 60 / sold | 250,000.00 | 273,000.00 | 6,200,548.28 | 2171.26% | 2,821,413.60 | 0.00 |
| operating_but_no_exit | 60 / unrealized_at_horizon | 250,000.00 | 273,000.00 | 0.00 | -100.00% | -261,354.75 | 719,087.00 |

A no-exit cash ROI of -100% means nothing has been paid back within the horizon; it does not declare the remaining claim worthless. Terminal loss probability therefore has bounds.

## Conditional weighted profile

- `expected_cash_outflows`: 250,880.00
- `expected_cash_receipts`: 1,492,201.81
- `expected_cash_net_to_horizon`: 1,241,321.81
- `expected_cash_only_npv`: 498,870.61
- `expected_mark_inclusive_npv`: 534,621.95
- `expected_cash_roi_to_horizon`: 446.64%
- `ratio_of_expected_receipts_to_expected_principal`: 6.42
- `probability_cash_not_recovered_by_horizon`: 45.00%
- `probability_unrecovered_cash_exceeds_budget`: 45.00%
- `terminal_loss_probability_bounds`: [35.00%, 45.00%]
- `probability_unrealized`: 10.00%
- `worst_tail_mean_unrecovered_cash`: 273,000.00
- `tail_mass`: 5.00%
- `interpretation`: Conditional on supplied exhaustive, mutually exclusive scenario probabilities; not calibrated failure rates.

## What changes the example?

| Input change | Scenario outcome | Change in cash-only NPV |
|---|---|---:|
| annual_discount_rate = 0.05 | sold at month 60 | 198,705.70 |
| annual_discount_rate = 0.3 | sold at month 60 | -155,865.69 |
| exit_revenue_multiple = 2 | sold at month 60 | -118,502.61 |
| exit_revenue_multiple = 6 | sold at month 60 | 118,502.61 |
| cost_per_lead = 16 | sold at month 60 | 94,156.14 |
| monthly_price = 80 | sold at month 60 | -87,889.11 |
| monthly_price = 120 | sold at month 60 | 87,889.11 |
| conversion = 0.064 | sold at month 60 | -75,324.91 |
| conversion = 0.096 | sold at month 60 | 75,324.91 |
| cost_per_lead = 24 | sold at month 60 | -62,770.76 |
| monthly_churn = 0.024 | sold at month 60 | 49,822.23 |
| monthly_churn = 0.036 | sold at month 60 | -41,252.33 |
| fixed_cost = 9600 | sold at month 60 | 12,528.85 |
| fixed_cost = 1.44e+04 | sold at month 60 | -12,528.85 |
| annual_discount_rate = 0.15 | sold at month 60 | 0.00 |

## Hand-checkable inverse questions

Separate simplified illustration: invest 100,000 for 10%, no fees, no follow-on, one receipt after five years, annual hurdle 15%.
- Required equity proceeds pool for NPV break-even: 2,011,357.19.
- With success receipt 400,000 and failure receipt 10,000, the two-state probability boundary is 49.01%. This is a required threshold, NOT an estimated chance.

## Next measurements, before any real investment interpretation

1. Bind operating assumptions to cohort/channel evidence; retain source, dates, definitions and uncertainty.
2. Replace simplified common-equity terms with the actual fully diluted cap table and payout rights.
3. Establish whether later financing and a liquidity event are plausible; do not condition every state on successful fundraising.
4. Justify the scenario set, weights, horizon and discount convention independently.
5. Review capacity, collection timing, taxes and failure recovery before transferring this adapter to a real company.

Calculation tests establish software behavior only. No empirical startup forecasting validation has been performed.
