# Input, provenance and computation contract

## Readiness is a separate output

A leaf must be identifiable by entity, definition, unit, frame, time window and
source. Q1/Q2/Q3 describes the measurement route; D0/D1/D2 describes availability.
Neither code is a credibility score. Unknown, not-applicable and measured zero
remain different states. `registry/measurement_template.json` is a missing-data
example; `validate_measurement` rejects it as a numeric input until evidence or
an explicitly labeled assumption is provided.

The scenario engine consumes explicit numeric assumptions; it does not ingest
real observations or automatically bind this evidence registry. The evidence
gateway is separately callable and tested. Automatic evidence-to-scenario binding,
source verification and learned parameter updates remain unimplemented.

## Numeric boundary

- One three-letter currency label per case; each scenario must match it. The
  label is validated syntactically, not looked up in a currency registry. No FX
  conversion is inferred. Nominal cash and nominal annual discount rates must match.
- Month integers; effective annual discount rates; customer churn per month.
- Percentages are fractions: `0.20`, not `20`. Conversion/churn/ownership/probability
  have explicit [0,1] validation. Required fields, NaN, infinity and booleans fail.
- The engine rejects unknown fields instead of silently ignoring a guarantee,
  unsupported contract term or another resource obligation.
- Complete scenario weights must sum to one; no renormalization. Missing weights
  suppress all weighted metrics. Stated weights are assumptions, not verified facts.

## Timing and accounting contract

Initial primary company funding enters company cash at month zero; the focal
investor's subscription leaves investor cash at the same time. Upfront investor
fees are separate external expenses. Each later month executes in this order:

1. Complete a supplied common-equity financing event and update ownership.
2. Record that month's investor subscription and administrative cash expense.
3. Apply customer churn, new contacts/conversion and capacity constraints.
4. Collect full-month customer revenue; account for operating costs, capex,
   cash tax and the declared working-capital increase.
5. If funds are insufficient, record unpaid obligations and stop. Otherwise
   continue, unless a supplied end-of-month failure shock occurs.
6. At closure/sale, calculate the net equity pool and contractual allocation.
   If there is no exit, retain the mark separately and make no exit payment.

There are no dividends or secondary sales in this adapter. All operating cash
is retained until a liquidity event. Events after closure are not executed.
Fixed operating inputs stay constant within a scenario; schedules, reactivation,
seasonality and adaptive policies require explicit future adapters.

## Report contract

Outputs include individual scenario traces and provenance hashes, plus:

- principal actually paid versus all cash paid;
- cash receipts versus unliquidated claims;
- cash ROI and gross principal MOIC to the horizon, with named denominators;
- annual IRR only when a conventional terminal cash sequence permits it;
- cash-only NPV, conditional mark-inclusive NPV and priced-time adjustment;
- peak net cash committed and sustained nominal cash payback time;
- scenario envelopes and, when weights exist, conditional probability of
  unrecovered cash, budget exceedance, terminal-loss bounds and a tail summary.

No `invest`, `reject`, `quality_score` or `success_probability` classifier is
produced. A zero shadow price can be explicitly chosen; an unknown shadow price
cannot be silently replaced by zero when hours are positive.

## Invariant and counterexample checks

Company cash reconciles after recognizing unpaid obligations. Equity allocations
sum to the available pool. Fundraising does not create operating revenue.
Follow-on ownership has a matching cash subscription. A later funding event
cannot repair an already terminated path. No exit is not final realized loss.
An additional independent preferred class is not reduced to an ownership fraction.

The tests establish these local properties. They do not establish the behavior
of a real startup, the validity of an exit multiple, or the reliability of an
investor's assumptions. Reopen the relevant adapter when observed cash/customer
paths contradict its assumptions, not merely when a metric is inconvenient.
