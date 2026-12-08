# Investment as a system of transformations — V0.2

Scope clarification: this is the **computational adapter map**, not a full
realization of the original theory. The expanded twelve-group conceptual
decomposition is in [THEORY.md](THEORY.md). Its proposed measurements and process
contracts must not be mistaken for automatically inferred numerical parameters.

The object being modeled is an investment relationship through time. The output
is an exposure profile, not a recommendation or a universal startup score.
The original V0.1 is preserved. This decomposition is an assistant-authored
proposal; computational identities are distinct from empirical hypotheses.

## 1. Zoom out: whose value, under which constraints?

At the portfolio scale, the investor has liquid resources, time, existing
commitments and liabilities. A startup investment changes that state. Its
contribution depends on the investor's horizon and liquidity needs, not only
on whether the startup grows. Portfolio correlations and the investor's own
liabilities remain OPEN; a one-deal model cannot infer diversification benefits.

At the relationship scale, distinguish three boundaries:

1. Customer: receives an outcome; pays money, time, switching effort or attention.
2. Company: produces and distributes that outcome; receives revenue; pays costs.
3. Investor: supplies capital/services; obtains contractual claims, not company revenue.

The same transfer is an outflow on one boundary and an inflow on another. It must
not be counted twice within a consolidated boundary. Equity issuance is financing,
not revenue; investor hours are resources, not automatically company cash.

## 2. Hierarchy: what contains what?

```mermaid
flowchart TD
    P[Investor portfolio: resources and obligations] --> R[One investment relationship]
    R --> I[Investor resource system]
    R --> B[Startup operating system]
    R --> C[Ownership and contractual claims]
    R --> U[Evidence and uncertainty]
    I --> IC[Cash commitments, fees and follow-on calls]
    I --> IT[Hours, assets, guarantees and opportunity cost]
    B --> M[Demand and adoption]
    B --> O[Delivery capacity and quality]
    B --> F[Revenue, costs and liquidity]
    C --> D[Issuance and dilution]
    C --> W[Exit or liquidation allocation]
    U --> E[Observation, assumptions and missing data]
    U --> S[Conditional scenarios and sensitivity]
    M --> L[Eligible people, contacts and paid conversion]
    M --> H[Retention, churn and repeat use]
    O --> K[Units, capacity, labor and variable cost]
    F --> CF[Monthly cash balance and unpaid obligations]
```

This tree is a view of containment, not a causal proof. Nodes also have lateral
links and time-indexed feedback. Founder capacity can affect both production and
distribution; it is one identity, not two independent scores to add together.

## 3. Process chain: what feeds what?

```mermaid
flowchart LR
    A[Terms and resource commitments] --> B[Company resources at month t]
    B --> C[Acquisition and delivery]
    C --> D[Customer use and payments]
    D --> E[Costs and company cash]
    E --> F{Continue, fund, sell or close}
    F -->|next month| B
    A --> G[Ownership after issuances]
    F -->|liquidity event| H[Debt, costs and equity pool]
    G --> I[Allocate investor proceeds]
    H --> I
    I --> J[Investor cash, time and risk profile]
    E --> K[Measurements and forecast errors]
    K --> L[Revised assumptions with provenance]
    L -->|new model revision| A
```

The last feedback is a research workflow, not an implemented autonomous learner.
The engine runs supplied scenarios and keeps traces. A real observation may
invalidate a transition without invalidating an accounting identity.

## 4. Fractal expansion to executable leaves

| System | Local input → transformation → output | Executable leaves / units | Next evidence if unknown |
|---|---|---|---|
| Investor commitment | Cash/time rights → dated contribution → claim plus resource depletion | Investment and fees: currency; hours: hour/month; shadow value: currency/hour | Term sheet, payments, time log; unknown shadow value remains null |
| Customer acquisition | Budget and eligible population → qualified contacts → paying entrants | Spend: currency/month; CPL: currency/contact; conversion: customer/contact | Channel experiment with a defined cohort and cost attribution |
| Customer continuity | Previous customers → exits and retained use → retained customers | Churn: fraction/month; customer count | Cohort activity/billing history; separate customer and revenue churn |
| Delivery | Demand and capacity → fulfilled service → active billable customers | Customer slots; price/customer/month; cost/customer/month | Capacity test and actual delivery quality; do not count undelivered demand as revenue |
| Liquidity | Cash plus receipts/funding → payments → closing cash/unpaid obligations | All cash in one currency/month | Bank ledger, receivables, tax and working-capital schedules |
| Ownership | Old shares and issuance terms → subscription → new fraction | Pre-money and raised amount: currency; ownership: fraction | Fully diluted cap table; option pool and convertibles require additional adapters |
| Liquidity event | Operating asset value and cash → senior claims/costs → equity pool | Enterprise value, cash, debt, closing costs | Transaction terms or explicitly hypothetical exit assumptions |
| Allocation | Equity pool and rights → waterfall → holder proceeds | Ownership; preference basis and multiple | Actual contract, class seniority and participation terms |
| Investor outcome | Dated payments/receipts → aggregation/discounting → return profile | Cash profit, MOIC, ROI, NPV; eligible IRR | Cash timing; discount-rate rationale; taxes explicitly supplied |
| Risk synthesis | Exclusive scenarios plus supplied weights → distribution → exposure measures | Scenario probability, loss budget, tail mass | Probability provenance/calibration; absent weights yield only ranges |

Each row can be opened further. For example:

`investor cash receipt → equity allocation → net equity pool → enterprise value
and debt → operating output → delivered customer-months → retained + new customers
→ qualified contacts × conversion → spend / cost per qualified contact`.

Every arrow has conditions. `spend / CPL` is a local response assumption; it is
not a law that spend always buys proportional attention. If saturation, learning,
referral or channel interaction matters, replace that adapter with measured
response curves, keeping the parent input/output contract.

## 5. Where the original twelve groups enter

| V0.1 group | Concrete route into the model | What is deliberately not scored |
|---|---|---|
| Seed | Product variants change conversion, retention, price or delivery cost under tests | Idea originality as a multiplier of cash value |
| Market/demand | Eligible population, contact cost, conversion, willingness to pay | Market size automatically becoming achievable revenue |
| Capital mechanism | Initial and later subscriptions, dilution, payout rights | All money being economically equivalent |
| Founder | Execution delays, capacity, cost, learning and transfer experiments | A personality/title score posing as observed ability |
| Team | Capacity, fixed cost, delivery quality and coordination constraints | Sum of individual scores equaling team capability |
| Production | Capacity, fulfillment, variable cost, capex | Demand being sufficient for delivery |
| Distribution | Acquisition spend, contact cost, conversion and channel dependence | Views or clicks being purchases |
| Value capture | Customer receipts, operating costs, cash versus profit | Customer benefit equaling investor return |
| Ecosystem | Scenario changes to prices, costs, churn, supplier availability | Independent risk multipliers without joint evidence |
| Environment | Conditional shocks, currency and cash obligations | One universal country/sector penalty |
| Stability/scalability | Cash survival, capacity ceilings, next-round conditions | Growth necessarily improving liquidity |
| Timing | Months, delays, financing dates and exit timing | Eventual receipt being available cash today |

## 6. Endogenous versus supplied variables

**Computed:** customers under the selected adapter, monthly revenue/cost/cash,
insolvency trigger, ownership under priced common rounds, equity allocation,
investor cash metrics and statistics conditional on supplied weights.

**Supplied assumptions:** conversion/churn/price/cost/capacity, financing events,
future valuations, exit availability/multiple, shocks and scenario weights.
Founder skill, latent demand and product usefulness do not become numbers merely
because the engine needs them. Their evidence must constrain these assumptions.

**Structural OPEN branches:** physical inventory, long receivable delays beyond a
supplied working-capital delta, lending, marketplaces with take rates, multi-class
preferred/SAFE/convertible terms, options, foreign exchange, tax law, guarantees,
portfolio dependencies, endogenous follow-on policies and empirical calibration.
Noncash benefits such as strategic access stay as separately described outcomes
unless an explicit valuation method exists. None is silently treated as zero value.

## 7. Process ownership and evidence loop

| Process | Trigger / input | Output consumer | Retained state / invariant |
|---|---|---|---|
| Define | Decision frame changes | Registry and scenario author | Units, time, owner, source and missingness |
| Bind | Evidence/assumptions available | Scenario validator | Observed/assumed/forecast never conflated |
| Compute | Valid scoped case | Monthly trace then payout calculator | Cash and equity conservation |
| Compare | Same frame, changed input or adapter | Sensitivity report | Preserve baseline and exact changed field |
| Measure | Important unresolved leaf | Next model revision | Observation and method, not model self-confirmation |

The recursion stops at a testable leaf or an identified evidence gap. It does not
stop merely because a label has been replaced by a more technical label.
