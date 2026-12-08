# Theory decomposition and implementation boundary

The original theory is the parent framework. The financial engine is one scoped child; Discovery Loop is one public-evidence application.

**Status:** authored conceptual decomposition across all twelve original groups. This does not mean every branch is executable or empirically established.

## Three different outputs

- Seed: incremental usefulness of components and their arrangement, relative to a task and baseline.
- Growth: feasible production, adoption, survival, recovery and replication under constraints.
- Harvest: what this investor contributes, can receive, may lose, and must wait for under actual rights.

## Metaphor, mapping and recursion

Ask how the planting system works; map candidate relationships back to the startup; identify the limit of correspondence; formulate a target-domain hypothesis; design a measurement. A planting analogy generates questions, not proof. Repeat the input/process/output/evidence contract at the required depth.

Constants are invariant only relative to a declared comparison. Product components and their arrangement are separate interventions. Demand awareness, trial, payment and retention require separate observation; they are not an inevitable funnel.

Q1/Q2/Q3 describe direct measurement, indirect inference and future-dependent estimation. D0/D1/D2 describe available observations, obtainable missing observations and currently unobservable outcomes. A stored forecast does not turn its future target into an observation.

## Seed and product composition

Original anchor: sections 3; 5.1. Layer: seed.

| Input | Process | Output |
|---|---|---|
| Reference tasks and existing solutions | Choose the comparison frame and invariant functions | Baseline and component ontology |
| Components, interfaces and ordering | Construct component and arrangement variants | Versioned candidate configurations |
| Candidate configurations and matched tasks | Compare quality, adoption, cost and time | Outcome vector and conditional differences |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| accepted_quality | task-specific unit | A declared task outcome, not a novelty rating |
| trial_conversion | fraction | Eligible exposed units that complete a defined trial |
| retention | fraction/cohort/window | Original eligible cohort meeting the activity criterion |
| integration_cost | currency/configuration | Full cost of connecting and maintaining the variant |

**Measurement plan:** P1: compare baseline, component addition and reordered composition under controlled allocation; preserve failures.

**Potential adapter route:** `operating.conversion`, `operating.monthly_churn`, `operating.variable_cost_per_customer`.

**Open boundary:** No executable product-composition generator or causal effect estimator; no originality-to-value multiplier.

## Market and demand development

Original anchor: sections 4; 5.2. Layer: seed and growth.

| Input | Process | Output |
|---|---|---|
| Population definition and reachable segment | Separate need, awareness, access and budget | Eligible segment with explicit exclusions |
| Information or experience intervention | Test changes in comprehension and trial behavior | Measured state transitions and intervention cost |
| Offer, price and trial experience | Observe purchase or nonpurchase under actual constraints | Paid adoption and collection timing |
| Use history and alternatives | Observe retention, exit and return over a fixed window | Cohort transitions, not an inevitable funnel |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| eligible_population | person or organization | Reachable qualified units under the stated segment |
| state_transition | fraction/origin-state/window | Destination count divided by eligible origin-state count |
| education_cost | currency/assigned unit | Attributed intervention spending; shared CAC costs counted once |
| conversion_delay | day | Time from assigned intervention or offer to defined event |

**Measurement plan:** P2: randomize at a feasible unit, record baseline state, paid behavior and delayed retention; account for spillovers.

**Potential adapter route:** `operating.eligible_prospects`, `operating.conversion`, `operating.monthly_churn`, `operating.monthly_price`.

**Open boundary:** Latent-need identification and endogenous education/price response are not implemented.

## Capital and contractual mechanism

Original anchor: sections 5.3. Layer: growth and harvest.

| Input | Process | Output |
|---|---|---|
| Investor constraints and proposed contribution | Specify dated cash and noncash obligations | Commitment schedule with limits |
| Contract and fully diluted cap table | Apply issuance and subscription terms | Ownership and governance rights |
| Milestone evidence and financing conditions | Determine eligibility for the next tranche | Conditional financing event or no financing |
| Distributable pool and class rights | Apply claim seniority and distribution rules | Holder-specific receipt and residual claim |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| subscription | currency/event | Actual primary cash supplied by the focal investor |
| ownership | fraction/fully diluted basis | Holder entitlement after the stated issuance |
| milestone_date | date | Evidence-conditioned release point, not automatic cash availability |
| noncash_commitment | typed resource unit | Hours, assets or guarantees retained separately until priced |

**Measurement plan:** Reconcile signed terms, cap table and payment ledger; stress delayed or refused follow-on funding.

**Potential adapter route:** `terms.initial_investment`, `terms.initial_pre_money`, `round.company_raise`, `round.investor_subscription`, `terms.preference_multiple`.

**Open boundary:** Adaptive tranche policy, governance effects, guarantees and multi-class instruments remain open.

## Founder execution and correction

Original anchor: sections 5.4. Layer: growth.

| Input | Process | Output |
|---|---|---|
| Bounded task, resources and acceptance criterion | Plan and execute with observable decisions | Accepted output, cost and delay |
| Observed mismatch and available feedback | Revise the process and retest on another task | Correction trace and transfer evidence |
| Documented process and reduced founder involvement | Transfer a function to another operator | Continuity or measured dependency |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| accepted_completion | fraction/declared tasks | Accepted tasks divided by all assigned eligible tasks |
| correction_latency | day/mismatch | Time to a verified correction, not a claim of learning |
| transfer_quality | task-specific unit | Successor output under documented assistance limits |

**Measurement plan:** P3: standardize task constraints, retain attempt logs, use held-out transfer tasks, record assistance and prior familiarity.

**Potential adapter route:** `operating.capacity`, `operating.fixed_cost`.

**Open boundary:** Founder ability is not inferred from a title; skill-to-parameter causal binding is unimplemented.

## Team coordination and continuity

Original anchor: sections 5.5. Layer: growth.

| Input | Process | Output |
|---|---|---|
| Roles, tasks and capacity requirements | Recruit, onboard and assign work | Available role coverage and onboarding cost |
| Interdependent tasks and interfaces | Coordinate execution and quality control | Team-level accepted throughput and rework |
| Turnover or key-person absence | Replace roles and transfer retained knowledge | Restored capability and downtime |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| accepted_throughput | accepted unit/period | Team output after quality checks |
| coordination_load | hour/period | Meeting, handoff and rework time within a declared boundary |
| replacement_delay | day/role | Time until replacement independently satisfies acceptance |

**Measurement plan:** Compare team configurations at matched task mix; do not sum individual ratings or ignore coordination cost.

**Potential adapter route:** `operating.capacity`, `operating.fixed_cost`, `operating.variable_cost_per_customer`.

**Open boundary:** Recruitment dynamics, correlated absence and changing coordination costs are not modeled endogenously.

## Production and reproducibility

Original anchor: sections 5.6. Layer: growth.

| Input | Process | Output |
|---|---|---|
| Inputs, labor, technology and quality requirements | Transform resources into deliverables | Attempted output and resource consumption |
| Attempted output and acceptance criteria | Inspect, reject, rework or accept | Useful deliverable count and failure cost |
| Load and equipment/process state | Maintain, replicate or expand capacity | Quality-preserving capacity and investment need |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| accepted_yield | fraction/attempt | Accepted units divided by all attempts under the same definition |
| all_in_unit_cost | currency/accepted unit | Nonoverlapping resource costs divided by accepted output |
| capacity | accepted unit/period | Sustainable throughput at the stated quality and load |
| maintenance_delay | day/event | Unavailable production time during repair or upgrade |

**Measurement plan:** Retain failed attempts; test load and quality jointly; do not divide by zero accepted units.

**Potential adapter route:** `operating.capacity`, `operating.variable_cost_per_customer`, `operating.monthly_capex`.

**Open boundary:** Inventory, yield dynamics and process-specific capacity curves require alternative adapters.

## Distribution and customer access

Original anchor: sections 5.7. Layer: growth.

| Input | Process | Output |
|---|---|---|
| Reachable audience and channel budget | Deliver an offer to deduplicated eligible units | Qualified exposures and attributable spend |
| Exposures, trial and fulfillment constraints | Acquire and deliver to a customer | Paid new customer and delivery cost |
| Channel concentration and possible disruption | Replace a route or absorb loss of access | Recovered acquisition capacity and switching burden |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| qualified_contact_cost | currency/contact | Channel spending per distinct qualified contact |
| acquisition_cost | currency/new paid customer | Nonduplicated acquisition spending per acquired customer |
| channel_dependence | fraction/new customers/window | Share of acquisition depending on a specified route |

**Measurement plan:** Use cohort and channel identifiers; measure incremental acquisition where identifiable; exclude undelivered demand.

**Potential adapter route:** `operating.acquisition_spend`, `operating.cost_per_lead`, `operating.conversion`.

**Open boundary:** Channel interaction, attribution, referral and replacement processes are not automatically inferred.

## Value creation, collection and cash

Original anchor: sections 5.8. Layer: growth and harvest.

| Input | Process | Output |
|---|---|---|
| Delivered outcome and customer alternative | Estimate incremental customer benefit net of adoption burden | Customer outcome vector |
| Buyer, offer, price and transaction rules | Contract, bill and collect | Company cash receipts and receivables |
| Receipts, delivery and operating obligations | Reconcile expenses, investment and working capital | Company liquidity and financing gap |
| Available resources and obligations | Retain, reinvest or distribute under actual terms | Next-period resources or investor payment |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| customer_benefit | task-specific unit | Measured change against a named alternative; not revenue |
| collected_receipts | currency/period | Cash actually received, distinct from booked revenue |
| unit_contribution | currency/delivered unit | Receipt convention minus declared variable cost |
| available_cash | currency/date | Unrestricted balance after identified obligations |

**Measurement plan:** Reconcile invoices, collection, costs and cash; avoid counting saved labor twice as both cost savings and output value.

**Potential adapter route:** `operating.monthly_price`, `operating.variable_cost_per_customer`, `operating.fixed_cost`, `operating.monthly_working_capital_increase`.

**Open boundary:** Customer willingness to pay, deferred collection and alternative commercial models require new evidence/adapters.

## Competitive and dependency ecosystem

Original anchor: sections 5.9. Layer: seed and growth.

| Input | Process | Output |
|---|---|---|
| Current alternatives and customer switching conditions | Compare the offer with real substitutes | Relative benefit and switching burden |
| Supplier, platform and partner dependencies | Trace disruption and feasible replacement | Exposure, replacement cost and delay |
| Transferable knowledge, interfaces and rights | Evaluate possible imitation under a stated effort | Conditional replication cost and differentiation lifetime |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| switching_burden | currency and hour/switch | Customer resources required to change alternatives |
| input_dependence | fraction/critical input | Share reliant on a named supplier or platform |
| replacement_time | day | Time to an acceptable alternative under a specific disruption |

**Measurement plan:** Trace shared dependencies across risks; use observed offers or scoped replication exercises instead of moat scores.

**Potential adapter route:** `operating.monthly_price`, `operating.monthly_churn`, `operating.variable_cost_per_customer`.

**Open boundary:** Competitive dynamics and joint supplier shocks are supplied scenarios, not calibrated response models.

## External operating conditions

Original anchor: sections 5.10. Layer: growth.

| Input | Process | Output |
|---|---|---|
| Jurisdiction, infrastructure and social setting | Identify constraints on the chosen process | Applicable permissions, costs and access limits |
| Macroeconomic or technical change | Specify affected mechanisms and event timing | Conditional input changes or process invalidation |
| Constraint change and adaptation options | Choose a feasible response subject to resources | Adaptation cost, delay or closure condition |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| compliance_cost | currency/period or event | Obligations for a specified jurisdiction and activity |
| infrastructure_availability | fraction/time window | Service meeting the defined availability criterion |
| adaptation_delay | day/event | Time until the altered process meets constraints |

**Measurement plan:** Use applicable dated sources and joint stress scenarios; no universal country or industry multiplier.

**Potential adapter route:** `operating.fixed_cost`, `operating.monthly_cash_tax`, `scenario.forced_failure_month`.

**Open boundary:** FX, legal interpretation and endogenous macro response are outside the executable adapter.

## Stability, recovery and replication

Original anchor: sections 5.11. Layer: growth.

| Input | Process | Output |
|---|---|---|
| Resource buffers and recurring obligations | Check continuing ability to operate | Survival margin and failure trigger |
| Disruption and retained processes | Restore minimum viable operation | Recovery time and loss during interruption |
| One functioning unit and expansion budget | Replicate roles, interfaces and capacity | New accepted capacity and ramp delay |
| Higher load and repeated units | Compare marginal cost and quality at scale | Bottleneck or sustainable expansion boundary |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| runway | period | Cash/burn only under positive stationary net burn; otherwise use a schedule |
| recovery_time | day/disruption | Time to a defined minimum operational capability |
| replication_cost | currency/unit system | Cost of recreating accepted capacity with required support |
| quality_at_load | task-specific unit/load | Acceptance performance at stated utilization |

**Measurement plan:** P4: repeat a unit with a new operator or location; record ramp costs, downtime and service quality under load.

**Potential adapter route:** `terms.initial_company_cash`, `operating.capacity`, `operating.fixed_cost`, `operating.monthly_capex`.

**Open boundary:** Dynamic scaling, recovery policy and quality degradation curves remain proposed, not implemented.

## Timing, latency and obsolescence

Original anchor: sections 5.12. Layer: all layers.

| Input | Process | Output |
|---|---|---|
| Dated events and process prerequisites | Compose a feasible event schedule with dependencies | Delivery, funding and collection dates |
| Process delays and changing alternatives | Compare benefit arrival with resource exhaustion and obsolescence | Liquidity gap and time-sensitive opportunity boundary |

| Measurement leaf | Unit | Operational definition |
|---|---|---|
| process_latency | day/transition | Elapsed time from specified input availability to accepted output |
| funding_date | month/event | Date of available proceeds rather than a fundraising intention |
| liquidity_date | month/event | Date cash is accessible to the investor, not a paper mark |

**Measurement plan:** Attach time to every record; distinguish observed duration from a forecast; test delayed funding before assuming rescue.

**Potential adapter route:** `round.month`, `scenario.months`, `scenario.forced_failure_month`, `discount_rate_annual`.

**Open boundary:** Critical-path scheduling, adaptive policies and endogenous obsolescence are not implemented.

## Connections and retained uncertainty

Containment, temporal ordering, resource transfers, contracts, measurements and causal hypotheses are different relation types. Time-index feedback: resources at t affect production and receipts at t, which affect resources at t+1. Correlated risks must not be multiplied as independent probabilities.

The process registry records candidate cross-group dependencies separately from group membership. Parameter bindings are proposed interpretation routes, never automatic numerical inference. A founder task result cannot directly become a churn estimate without a justified relationship.

## Acceptance boundary

This map contains 12 groups, 39 process sketches and 42 illustrative measurement leaves. They are distinct from the existing 37 executable numeric inputs. Counts establish structure only. Each branch can be opened further when its measurement or mechanism is inadequate. These sketches do not instantiate every operational contract field; see [the source audit](audit/COMPLETENESS_REVIEW.md) and [operational protocol](audit/OPERATIONAL_SPEC.md).

See [the full theory-first paper](paper/paper.md), [financial formulas](FORMULAS.md), [data contract](DATA_CONTRACT.md), and [original concept](startup-investment-framework-v0.1.md).
