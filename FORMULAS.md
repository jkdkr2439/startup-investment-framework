# Computational core and conditions — V0.2

The equations below form a chain of explicit transformations. They do not form
a universal startup-value score. Accounting identities, contract models and
behavioral assumptions have different evidence requirements. All values use one
nominal currency and a declared time basis; no currency or inflation conversion
is inferred. `t` is a month, and annual discounting uses `t/12`.

## 1. General system boundary

For a retained resource stock:

\[
x_{t+1}=x_t+\operatorname{inflow}_t-\operatorname{outflow}_t.
\]

This identity does not predict either flow. The process hypothesis supplies
those flows; measurements test it. Cash, customers, labor hours and knowledge
have different units and cannot be summed without a justified conversion.

The investor supplies a vector, not initially a scalar:

\[
I_t=(\text{cash},\text{hours},\text{assets/services},\text{guarantees},\text{rights surrendered})_t.
\]

The output is likewise a vector: cash receipts, remaining claims, noncash
benefits, obligations, elapsed time and unresolved exposures. V0.2 computes cash
and explicitly priced time; other resources remain OPEN, never invented inputs.

## 2. Customer and operating adapter

For a simple recurring customer business, with one contact per prospect:

\[
L_t=\min(M_t,A_t/c_t),\quad N_t^{ret}=N_{t-1}(1-h_t),
\]
\[
N_t^{new}=\min(L_t q_t,\max(0,K_t-N_t^{ret})),\quad
N_t=N_t^{ret}+N_t^{new},\quad M_{t+1}=M_t-L_t.
\]

`M`: remaining eligible distinct prospects; `A`: acquisition spend;
`c`: cost per qualified contact; `q`: contact-to-paid conversion; `h`: monthly
customer churn; `K`: billable capacity. Counts can be fractional because this
adapter is a deterministic scenario mean, not a simulated population of people.
Churn happens first, new customers enter next, and all retained/new customers
are billed for a full month. This convention must change for prorated billing.

\[
Revenue_t=N_t p_t,\quad VariableCost_t=N_t v_t,
\]
\[
Contribution_t=N_t(p_t-v_t),\quad
OperatingCash_t=Revenue_t-VariableCost_t-F_t-A_t.
\]

`p`: monthly price/customer; `v`: variable cost/customer/month; `F`: fixed
operating cash cost. Acquisition cost is accounted for once. `Contribution` here
is before acquisition spend; alternative conventions need explicit labels.

\[
Cash_t^*=Cash_{t-1}+Funding_t+OperatingCash_t-Capex_t-Tax_t-\Delta NWC_t.
\]

The adapter assumes same-month collection/payment except for the supplied net
working-capital increase. It has no monthly dividends. Positive company cash is
retained; it is not an investor receipt. Future funding is scenario-contingent.

If `Cash* < 0`, there is a financing gap. The run stops, actual cash is zero,
and `-Cash*` becomes unpaid operating obligations included ahead of equity.
No later round automatically rescues a company that has already stopped.
Monthly granularity does not establish intramonth solvency.

Useful local diagnostics, with narrow conditions:

\[
CAC_t=A_t/N_t^{new},\qquad
N_{break-even}=(F_t+A_t)/(p_t-v_t).
\]

CAC is undefined at zero new customers. The break-even formula needs positive
unit margin and constant costs; capex, tax, working capital and financing are
not included. A capacity below this customer threshold is a structural obstacle.
Stable-cohort, uncapped, undiscounted contribution LTV is approximately
`(p-v)/h` when `h>0` and lifetime starts with a paid period. This optional
stationarity approximation is documented, not used to infer company value.

## 3. Ownership and subsequent resource demands

At an initial priced round with pre-money value `V0`, total new primary money
`K0`, and this investor's subscription `J0`:

\[
\alpha_0=J_0/(V_0+K_0).
\]

At a later common-equity round:

\[
\alpha_{t+}=\frac{\alpha_{t-}V_t+J_t}{V_t+K_t}.
\]

This assumes the same issuance price for all new common investors, no option-pool
top-up, no secondary sale, and a fully diluted pre-money basis. If `J=0`, ownership
falls by `V/(V+K)`. Maintaining the same fraction requires `J=alpha*K` under these
conditions. Ownership growth is purchased with additional investor cash; it is
never a free adjustment of a percentage.

## 4. Enterprise value is not distributable equity

For a sale scenario, the demonstration adapter assumes:

\[
EV_T=12\,Revenue_T\,m_T.
\]

`m` is a supplied multiple of annualized last-month revenue, not an observed fair
value, a DCF result or guaranteed buyer offer. Another valuation adapter can
replace it. A failure uses separately supplied realizable operating-asset value.

\[
E_T=\max(0,EV_T+Cash_T-Debt_T-Unpaid_T-ExitCost_T).
\]

`EV` excludes cash and debt. Cash is added exactly once. A DCF adapter must avoid
also counting previously distributed cash or adding an equity valuation as if it
were enterprise value. These boundaries follow standard cash-flow matching [S3].

For common equity, investor gross proceeds are `alpha*E`. For one investor's
preferred claim over otherwise common equity, with preference `P=multiple*J0`:

\[
R_{nonparticipating}=\max(\min(E,P),\alpha E),
\]
\[
R_{uncapped\ participating}=\min(E,P)+\alpha\max(E-P,0).
\]

The first expression models the holder choosing preference or conversion; it
does not add both. In all supported cases, investor + other equity = `E`.
These are explicitly simplified contractual models. Multiple preferred classes,
seniority, participation caps, accrued dividends, SAFEs and anti-dilution need a
full cap-table waterfall. NVCA documents illustrate why actual terms matter [S2].
The implementation rejects later rounds when a preferred mode is selected.

No exit means no exit receipt. The estimated remaining claim is a separate
unrealized mark. Illiquidity and total loss are distinct possibilities [S1].

## 5. What the investor actually gives and receives

\[
CF_t=Receipts_t-Subscriptions_t-Fees_t-AdminCash_t-InvestorTax_t.
\]

All taxes are explicit scenario inputs; no jurisdictional tax law is inferred.
Let `O` be all investor cash outflows and `R` all actual cash receipts:

\[
CashNet=R-O,\quad ROI_{cash}=(R-O)/O,
\]
\[
MOIC_{gross\ principal}=R/\sum_t Subscriptions_t,
\]
\[
NPV_{cash}(r)=\sum_t\frac{CF_t}{(1+r)^{t/12}}.
\]

MOIC deliberately excludes fees from its denominator and is named accordingly;
cash ROI includes fees/taxes. A gross MOIC above one can still coexist with a
negative all-in cash ROI when costs exceed the gain on principal. For no-exit scenarios these
are cash-to-horizon measures, not final realized returns.

\[
NPV_{mark}=NPV_{cash}+ResidualMark_T/(1+r)^{T/12}.
\]

The mark-inclusive number is conditional valuation; the cash-only number answers
what money has returned. Never present their difference as accessible liquidity.

If hours have an explicit opportunity value `w_t`:

\[
NPV_{economic}=NPV_{mark}-\sum_t H_t w_t/(1+r)^{t/12}.
\]

When `w` is unknown and hours are positive, this output is unknown. Retain hours
separately. Do not subtract an extra foregone-return charge for capital while
also using that same opportunity return as the discount rate. Expected cash
flows still need a justified risk pricing/discount convention; merely putting
bad states into a probability distribution does not make expected cash flows
risk-free. Avoid an additional arbitrary haircut for the same modeled loss [S3].

IRR solves `NPV(IRR)=0`. V0.2 reports a root only for a conventional sequence
(negative flows then positive flows, one sign change). Zero receipts and mixed
sign-change cases get explicit unavailable statuses; no average of scenario IRRs
is reported. Peak net cash committed is `max_t max(0,-sum_{u<=t} CF_u)`.

## 6. Risk: several questions, several measures

For mutually exclusive and exhaustive joint scenarios with supplied weights
`p_s >= 0`, `sum p_s=1`:

\[
\mathbb{E}[NPV]=\sum_s p_s NPV_s.
\]

The expected ROI is `sum p_s ROI_s`. The ratio of expected receipts to expected
principal is a different statistic when subscriptions vary. Both get distinct
names. Do not compute independent success multipliers for founder, market and
team unless the required independence/conditional structure is established.

Let `U_s=max(0,O_s-R_s)` be cash not recovered by the scenario horizon.

\[
P(U>0)=\sum_s p_s 1[U_s>0],\quad
P(U>B)=\sum_s p_s 1[U_s>B].
\]

`B` is the investor's supplied loss/liquidity budget. These are cash-shortfall
measures, not automatically permanent capital loss. With unresolved no-exit mass
`p_open`, final loss probability lies between known liquidated-loss mass and
that mass plus `p_open`, conditional on the scenario set.

The worst-tail mean unrecovered cash averages the largest `U` values over exactly
the supplied tail probability mass. A boundary scenario contributes fractionally.
It is not a calibrated regulatory VaR/ES estimate or an ultimate-loss forecast.

Without complete probability weights, report the scenario table and min/max
envelope; all weighted outputs are null. Even with weights, omitted states and
incorrect assumptions can invalidate every number. Separate:

- outcome variability within an accepted model;
- uncertainty about parameters and probabilities;
- structural uncertainty about whether the model is applicable.

## 7. Reverse questions and value of information

For one all-cash common investment, no fees/follow-ons, a single terminal sale
and no interim payouts, NPV break-even requires:

\[
E^*=J_0(1+r)^T/\alpha.
\]

Here `T` is years. Required enterprise value is `E* - Cash + Debt + ExitCost`.
For two states with same initial commitment and horizon, success receipt `R+`
and failure receipt `R-`, the probability boundary is:

\[
p^*=\frac{J_0(1+r)^T-R_-}{R_+-R_-}.
\]

This is a threshold, not an estimated probability. A value outside [0,1] is
informative: do not clip it into a plausible-looking chance. Contract changes
or follow-on commitments require recomputation from the complete cash schedule.

To choose the next measurement, first inspect how a bounded change in an unknown
leaf changes the output. One-at-a-time sensitivity is conditional, not causal
attribution and not a joint risk distribution.

With explicit candidate actions, utility and joint state probabilities, the
perfect-information upper bound is `E[max_a U(a,s)] - max_a E[U(a,s)]`.
No action optimizer or value-of-information estimate is implemented yet; assigning
that value requires information absent from V0.1. This prevents calling every
additional measurement valuable simply because it adds another variable.

References S1–S3, scope and retrieval notes are in [SOURCES.md](SOURCES.md).
