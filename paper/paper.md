# Modeling Startup Investment as a System of Transformations

## From Seed, Growth, and Harvest to Measurable Investor Exposure

**Kevin T.N**  
Epistemologist, Vietnam  
8 December 2026 · Working paper, version 3.0

### Abstract

Startup investment is a relationship in which present resources enter a process of value creation and an investor receives contingent rights to future outcomes. This paper develops a conceptual framework around three questions: what a product configuration could make useful, whether an organization can realize and sustain that usefulness, and what a particular investor can recover under specified terms. A planting metaphor generates questions; bounded mapping, recursive process decomposition, and measurement contracts translate them into hypotheses about the target system. Twelve inquiry groups organize the framework. A source ledger preserves 89 inquiry rows, many containing multiple variables; 39 process sketches and 42 illustrative leaves are not a completeness claim. A narrower executable prototype uses 37 numeric inputs and eight financial formula groups. Four synthetic investment paths, a measurement-to-cash teaching chain, and 35 software tests examine supported behavior. The teaching chain shows how a better assumed conversion rate can coexist with failure before funding when delivery cost is included. Discovery Loop is a separate public-data readiness application. No evaluation validates the full theory empirically. The output is a set of seed, growth, and harvest profiles with conditional calculations and explicit gaps, rather than a universal score or a binary investment verdict.

**Keywords:** startup investment; system decomposition; analogy; measurement; investor exposure; conditional valuation

## 1. Investment as a resource transformation

An investor commits money, time, assets, access, or other resources to a process expected to create value. The investor does not automatically receive the product's usefulness, the company's revenue, or the company's entire terminal value. What can be received depends on ownership, contracts, subsequent financing, obligations, timing, and liquidity. The object of analysis is therefore the investment relationship through time, rather than the startup considered in isolation.

The original conceptual map [1] separates three objects: the idea or product configuration, the founder and team who implement it, and the system that produces, distributes, and captures value. It also separates three kinds of potential. **Seed potential** concerns useful outcomes made possible by a configuration. **Growth potential** concerns realization, continued operation, recovery, and expansion under constraints. **Harvest potential** concerns the investor's receipts, residual claims, losses, and waiting time. These are conditional profiles, not three scalar scores to multiply.

A useful product may be prohibitively expensive to deliver. A functioning company may consume cash before it collects payment. A successful company may produce a poor return for someone who paid too much or acquired unfavorable rights. Conversely, missing public evidence does not establish missing value. The framework connects these mechanisms while preserving their boundaries.

Young-company valuation already faces limited history, uncertain growth, financing dependence, and heterogeneous equity claims [2]. The contribution here is an explicit modeling procedure and its computational boundary: how questions become process hypotheses, how processes terminate in observable or missing quantities, and how those quantities connect to investor exposure. No new financial identity, exhaustive theory of entrepreneurship, or forecasting superiority is claimed.

![Three layers of investment potential](figures/potential-layers.png)

*Figure 1. The three layers answer different questions. Their connections require evidence and terms; a favorable result at one layer does not establish a favorable result at the next. The twelve inquiry groups can contribute to multiple layers. Investor constraints frame the entire analysis.*

## 2. From metaphor to a target-domain model

### 2.1 The planting relationship

The initiating metaphor is an investor supplying resources to a grower, who cultivates a seed under environmental conditions and shares the harvest according to an agreement [1]. Its useful structure is relational: resources are committed now, a transformation unfolds, adverse conditions may intervene, and an agreement allocates later outcomes. The metaphor generates questions before compressing them into familiar financial labels.

Ask what the seed contains, which conditions support growth, what the grower can maintain, when resources are needed, whether excessive resources can be harmful, who buys the produce, and who owns the crop. Then map each candidate relationship back to the startup. The mapping must state both correspondence and limit. Biological growth does not prove business growth; soil is not a complete market model; fruit is not profit; and more capital need not increase useful output.

**Table 1. Selected metaphor mappings.** A resemblance generates a question, not evidence that the target-domain relationship holds.

| Planting question | Target-domain question | Limit and next observation |
|---|---|---|
| What is the seed made from? | Which components and arrangements create useful differences? | Novelty is not usefulness; compare task outcomes against alternatives. |
| Does the soil support growth? | Can reachable customers obtain and pay for the benefit? | Markets can change; observe awareness, adoption and sustained use separately. |
| What can the grower maintain? | Can founder and team execute, correct and transfer a process? | Reputation is not a task result; observe bounded execution and handoff. |
| When is fertilizer needed? | Which financing amount and timing support which constraint? | Capital also changes rights; test bottlenecks and dilution. |
| Can one tree become an orchard? | Can an operating unit be replicated at acceptable quality and cost? | Coordination and congestion can change at scale; test the replicated system. |
| Who receives the fruit? | What cash or claim reaches each investor, and when? | Company value is not a holder's receipt; apply actual allocation terms. |

### 2.2 Recursive decomposition and the stopping rule

The procedure has six moves: choose the target frame; ask questions in a source analogy; propose a bounded correspondence; state a target-domain mechanism; define a measurement or counterexample; and revise the map. A rejected correspondence is not forced into a variable. Further analogies are optional when the target process is already explicit.

Recursion repeats the same questions inside an unresolved component. Production becomes resource acquisition, transformation, quality control, and delivery; quality control becomes an acceptance rule, sampling process, observation, and decision. Each child output has a consumer in a parent or neighboring process. Fractal describes this repeated modeling operation, not a claim of exact mathematical self-similarity in startups.

A leaf is adequate when its entity, definition, units, time window, source or assumption, computational role, and possible falsifier are clear enough for the requested analysis. Otherwise the result is a measurement gap. Detail depends on the modeler's purpose and resolution: a liquidity study needs different detail from a product-composition experiment. More variables do not by themselves improve a model.

![Recursive modeling procedure](figures/theory-recursion.png)

*Figure 2. A proposed modeling workflow. Evidence or a failed correspondence changes the next model revision. This is an analysis procedure, not an implemented autonomous reasoning or learning system.*

## 3. Representation: boundaries, state, and connections

Each system has a boundary and purpose; input sources; retained state; a proposed transformation; output consumers; constraints; timing; and evidence. A generic state description is:

$$
x_{t+1}=F(x_t,u_t,z_t;\theta),\qquad y_t=H(x_t;\eta). \tag{1}
$$

Here x is a typed state vector, u an action or commitment, z external conditions, and y an observation. F proposes a process and H an observation procedure. Their parameters are not known merely because they have symbols. Cash, customers, labor hours, and technical quality remain different components. Equation (1) is a representation contract, not a fitted universal startup model.

Containment answers what belongs to a system; a process connection identifies which output supplies which input. Resource transfers, contractual allocations, observations, temporal prerequisites, and causal hypotheses are different relation types. Ownership can follow stated terms, while the effect of a team configuration on quality requires investigation. A containment tree proves neither relationship.

Feedback must be time-indexed. Resources at time t support production and distribution, which affect receipts and the next resource state. Customer experience can inform the next product revision; errors can inform the next procedure. Record the returned observation, revision rule, actual change, and subsequent test. A feedback arrow alone does not establish useful learning.

### 3.1 Relative invariants, variants, and arrangement

A product has components, interfaces, ordering, and conditions of use. An invariant is what is held fixed within a comparison, not an eternally fixed market property. A variant can be a component, a parameter change, or a different arrangement of the same components. Today's distinction may become tomorrow's baseline.

Compare a baseline with a component addition and, separately, a changed arrangement. Preserve a vector of outcomes such as quality, conversion, retention, cost, and completion time:

$$
\Delta R=R_{variant}-R_{baseline}. \tag{2}
$$

The difference is descriptive unless the design supports attribution. Selection, task difficulty, familiarity, concurrent changes, and sampling error can explain an observed difference. Interactions can also make a combination differ from the sum of isolated components. The framework retains those questions rather than automatically assigning originality a monetary premium.

![Resource, operating and ownership process map](figures/investment-process.png)

*Figure 3. A proposed process map separates operations, ownership, and investor cash. Solid connections identify input dependencies; the dashed return path denotes the next period. Business-response connections require evidence. The diagram does not imply that every process is implemented or causally identified.*

## 4. Decomposition across the twelve inquiry groups

The groups retain the original scope [1]. Each expands into processes, measurement leaves, downstream uses, and unresolved mechanisms. Overlap in influence must not duplicate entities or costs. A founder doing production work is one resource identity, not two independent contributions. The companion map contains 39 process sketches and 42 illustrative measurement leaves, distinct from the financial adapter's 37 numeric inputs. These sketches do not yet instantiate every field of an operational process contract. The companion source ledger maps all 89 inquiry rows in section 5 of the original document to English operational prompts. A row may bundle several variables; neither 89 nor 42 is an atomic-variable completeness count. Appendix A identifies items requiring additional decomposition.

### 4.1 Seed and product composition

Choose a reference task and existing alternatives; define a baseline; identify interfaces; construct variants; compare outcomes. Leaves include accepted task quality, trial conversion, cohort retention, and integration or maintenance cost. Counts of features or similar products describe a search space, not usefulness. Test arrangements as well as additions. If an improvement disappears on a held-out task or requires disproportionate integration effort, reopen the hypothesis. Measurements may constrain conversion, retention, price, or cost assumptions only through an explicit relationship; one feature experiment does not identify all four. No product-composition generator or causal estimator is implemented here.

### 4.2 Market and demand development

Separate experienced problems, awareness, understanding, access, trial, payment, sustained use, and departure. Missing awareness is not proof of absent need; expressed interest is not paid demand. Information and experience may change behavior, but education does not guarantee demand creation. Budget, access, substitutes, and switching burden matter. For a fixed cohort, a possible state representation is:

$$
n_{j,t+1}=\sum_i n_{i,t}q_{ij,t},\quad q_{ij,t}\geq0,\quad\sum_j q_{ij,t}=1. \tag{3}
$$

States must be mutually exclusive and cover the cohort, including nonuse or exit. This permits skipped stages, persistence, and return paths; it is not an inevitable funnel. Transitions depend on cohort, window, offer, and intervention. New cohort entrants require additional inflows. This representation is proposed, not fitted or implemented; the existing adapter uses supplied conversion and churn.

### 4.3 Capital and contractual mechanism

Define investor limits and dated contributions; distinguish cash from noncash resources, primary issuance from secondary purchase, ownership from governance, and committed from contingent funding. Apply issuance to a fully diluted cap table and distribution terms to a defined pool. Contracts, payment records, and cap tables supply these quantities [3]. Additional ownership purchased in a later round requires additional cash. A financing intention is not available funding. Test delayed or refused tranches as well as completion. Priced common rounds and a restricted preferred calculation are implemented; adaptive financing, governance effects, guarantees, and general multi-class instruments are not.

### 4.4 Founder execution, correction, and transfer

Decompose ability into bounded execution, resource use, accepted output, response to error, and transfer to another task or operator. Measure accepted completion per assigned task, correction latency, repair cost, and successor performance under documented assistance limits. Retain unsuccessful attempts and initial familiarity. Observed task performance is evidence; a general ability claim is an inference. Titles and reputation cannot replace it. Missing history is not zero capability: a small scoped task can provide evidence. Any link to financial capacity, cost, or delay parameters remains a separate hypothesis. Failure without continuous founder intervention reveals a concrete dependency.

### 4.5 Team coordination and continuity

Separate recruitment and onboarding, task coordination and quality control, and replacement of lost capacity. Measure team-level accepted throughput, coordination and rework hours, replacement delay, and quality after handoff. Headcount and payroll matter, but summed individual ratings do not establish team capability. Shared dependencies and interface costs may make added people increase expense faster than useful output. Compare configurations under matched task mixes and resource boundaries. Reopen capacity assumptions when coordination, turnover, or quality changes. The financial adapter accepts capacity and costs; it does not generate recruitment, correlated absence, or coordination dynamics.

### 4.6 Production and reproducibility

Trace resource acquisition, transformation, inspection, rejection or rework, accepted delivery, maintenance, and expansion. The useful denominator is accepted output at a stated quality, not attempted activity. Leaves include accepted yield, all-in cost per accepted unit, sustainable capacity, repair time, and replication requirements. Costs need nonoverlapping boundaries: failed-run compute cannot be charged again if already included in total compute. At zero accepted output, cost per accepted unit is undefined. More load may change yield and delay rather than simply multiply output. Inventory, quality degradation, and process-specific congestion require additional adapters.

### 4.7 Distribution and customer access

Distribution transforms reachable demand and channel resources into qualified contact, trial, acquisition, and fulfilled access. Define denominators and deduplicate units across channels. Distinguish cost per contact, cost per new paid customer, delivery cost, and dependency on a route. Views and sign-ups are not paid, delivered service without measured transitions. Marketing and education may share expenses; count them once. A failed channel may require replacement time and resources. The executable adapter uses a finite prospect pool, contact cost, conversion, and capacity; referral, attribution, channel interaction, and replacement behavior remain outside it.

### 4.8 Value creation, capture, and collection

Follow customer outcome, company contracting and collection, company obligations, and allocation of remaining resources. Customer benefit can be time saved, lower cost, better quality, or earlier completion; it does not determine willingness to pay. Saved labor is not automatically cash saved. Counting the same labor saving and its full output benefit would double-count value. Revenue, contribution, profit, unrestricted cash, and investor receipts are different quantities. Financing is not operating revenue. The prototype assumes same-month collection except for an explicit working-capital adjustment; licensing, project, marketplace, or long-receivable models need suitable operating adapters.

### 4.9 Competitive and dependency ecosystem

Identify actual substitutes, switching burdens, suppliers, platforms, partners, and the ability to reproduce a useful configuration. Measure switching money and time, dependence on a critical input, and replacement cost and delay. Competitor count or historical share alone does not determine defensibility. Effects may enter through price, retention, input cost, access, or imitation time. These channels can share causes: two risks dependent on one platform are not independent because they occupy different checklist rows. The engine consumes joint scenario assumptions; it does not infer competitive response or calculate a numerical moat score.

### 4.10 External operating environment

Identify jurisdiction, infrastructure, economic conditions, and social setting for a specific activity. Determine applicable constraints, then trace changes into mechanisms, resources, or model validity. Leaves include relevant compliance expense, infrastructure availability, and adaptation time or cost. A country or industry label cannot supply a universal penalty. One shock may affect production, customers, distribution, and funding together; record a joint event and its transmission paths. Currency conversion, legal interpretation, and endogenous macroeconomic response are not implemented. Where they matter, results require externally supplied evidence and explicit adapters.

### 4.11 Stability, recovery, and scalability

Stability maintains a defined capability; recovery restores it after disruption; scalability expands capability or reach under quality and resource constraints. A functioning unit is not evidence that a larger system is feasible. Measure resource buffers, recovery time, replication cost, ramp delay, and quality at load. Reproduce a unit with a new operator or location and account for its support burden. Test dependencies and capacity constraints. Cash divided by burn is a runway approximation only for positive, approximately stationary net burn; otherwise use a dated schedule. Dynamic scaling and recovery remain proposed extensions beyond a supplied capacity ceiling and cash-survival boundary.

### 4.12 Timing, latency, and obsolescence

Time is a separate inquiry and an attribute of every other quantity. Compose prerequisites and dates for product completion, customer learning, delivery, collection, financing, replacement, and liquidity. Distinguish observed durations from forecasts. Later receipts cannot satisfy earlier obligations. Growth can increase working-capital needs before collection; delayed funding can arrive after closure. Compare benefit arrival with resource exhaustion and changing alternatives. The prototype uses integer months and an explicit event order; it does not establish intramonth solvency, adaptive scheduling, or the lifetime of a competitive advantage.

## 5. Evidence architecture and proposed experiments

### 5.1 Measurement route and data availability

The original map distinguishes Q1, direct operational measurement; Q2, indirect inference through proxies, rubrics, or experimental design; and Q3, estimation of outcomes not yet directly observable. It separately distinguishes D0, available observations; D1, observations missing but potentially obtainable; and D2, outcomes currently unobservable [1]. These are not quality scores. A direct retention measure can still be unavailable for a product that has not launched.

A record needs entity, comparison frame, operational definition, units, time and window, sample or denominator, source, method, status, and uncertainty or assumptions. Unknown, not applicable, withheld, and observed zero remain distinct. A stored forecast is evidence of a forecast, not observation of its future target. A founder's output can be observed while the inference about future ability remains uncertain.

Version definitions as well as numbers. Retention values with incompatible cohorts and activity criteria cannot be treated as the same measure. Preserve failed tests, contradictions, and superseded assumptions. Provenance enables review; it does not make a weak measurement strong. Candidate routes from observations to financial inputs require justification, not automatic substitution.

### 5.2 Four protocols to test uncertain transitions

**P1: components and arrangement.** Define tasks, a baseline, a component addition, and a rearrangement of the same components. Allocate trials or users appropriately, preferably randomly when feasible. Predefine accepted outcomes, budgets, follow-up windows, and practically meaningful changes. Record quality, adoption, cost, and time separately. Do not let an arrangement change silently alter several resources. Retain unsuccessful trials and test transfer to held-out tasks.

**P2: demand development.** Choose a segment and record initial awareness, access, and behavior. Compare an information or experience intervention with an appropriate control. Measure comprehension, trial, actual payment, delayed retention, cost, and time. Account for spillovers, unequal exposure, and attrition. A temporary survey response is not sustained use; an uncontrolled before-and-after change does not identify the effect of education.

**P3: execution and transfer.** Specify a bounded task, resources, and acceptance criteria. Retain attempts, errors, feedback, and verified corrections. Test a different task and a handoff, documenting assistance and familiarity. Report conditional performance rather than a universal founder trait. A transfer failure can change the mechanism hypothesis even when initial execution succeeded.

**P4: replication and recovery.** Reproduce a functioning unit under a new operator, location, or load at a predeclared quality threshold. Record ramp costs, coordination, downtime, recovery, and retained quality. Test removal of a dependency only where permissible and reversible. Constrain a particular expansion process instead of claiming scalability across arbitrary environments. **None of P1-P4 was executed in this study.** They are measurement designs, not empirical results.

### 5.3 Choosing the next observation

A gap matters through the output it blocks. Contract terms are prerequisites to explaining what a ticket buys; cash obligations and collection dates are prerequisites to near-term survival. Sensitivity can identify influential assumptions, but it is not causal attribution or a probability model. Numerical value of information additionally requires actions, utilities, joint probabilities, and an observation model. Those inputs are absent here. The measurement order is therefore dependency-based rather than claimed to maximize a computed information value.

### 5.4 Operational contracts and evidence binding

Begin a model instance by declaring the investor's purpose, resource and liquidity constraints, company and product boundaries, business-model branch, customer unit, currency, time step, horizon, contract and evidence cutoff. Record exclusions and the conclusions they block. An absent ownership contract prevents numeric allocation to the investor; it need not prevent a product comparison. Missing conversion evidence prevents a supported demand forecast but can still permit calculation of the conversion rate required for break-even.

Expand each relevant source inquiry into records with distinct units, timing, evidence and roles. A compound row covering payroll, productivity and turnover requires at least separate definitions for those quantities. Reuse the same resource identity across processes to avoid double counting. Stop at an operational leaf when its next use has a definition, compatible inputs and outputs, an evidence or assumption record, and a justified transformation. Otherwise mark the branch unresolved. Resolution depends on the analyst's purpose and acceptable precision; it is not fixed by a diagram's depth.

A reusable process contract must specify more than an input and an output. Table 2 gives the proposed minimum.

**Table 2. Operational process contract.** These fields must be instantiated for a particular use; the original process sketches do not fill every field.

| Contract element | What must be specified | Failure consequence |
|---|---|---|
| Identity and goal | Process/version, source questions, parent purpose and adjacent processes. | An isolated activity cannot establish a relevant conclusion. |
| Trigger and conditions | Entry event, entity/cohort, resources, time window and applicability. | A result outside the conditions cannot be transferred silently. |
| Transformation | Rule or mechanism hypothesis, units, alternatives and shared causes. | A label or arrow cannot replace the missing mechanism. |
| Acceptance and responsibility | Observable criterion, required evidence, operator and reviewer. | Unverified output remains provisional. |
| Failure and revision | Rejection, resource stop, contradiction, retained history and next test. | A favorable rerun cannot erase the failed prediction. |

The measurement record and the binding record are distinct. The former defines what was counted or inferred; the latter states which parameter it supports, any unit conversion, temporal alignment, transfer assumption and invalidation trigger. An observation of trial behavior cannot populate paid conversion. A 90-day outcome cannot become a monthly rate by changing its label. Provenance makes the mapping reviewable; it does not establish representative sampling, causal identification or future stationarity.

The current code checks one bounded conversion binding in the teaching example. Other inputs remain supplied assumptions. The companion operational supplement provides schemas for process, relationship, measurement, binding and profile records; a general engine covering every inquiry is not implemented. A disabled hypothesis should block or replace its downstream quantity under an explicit rule, not silently insert zero. There is no general hypothesis-switching graph in this prototype.

### 5.5 From protocol outline to a runnable study

P1-P4 are protocol families, not completed study plans. A particular study must declare its population, eligibility, assignment and analysis units, intervention, comparator, primary outcome, practical threshold, follow-up window, sample-size rationale, budget, attrition handling, analysis and uncertainty method, stopping rule, transfer condition and revision decision. If those choices remain unknown, the protocol is not ready to run. The framework does not prescribe a universal sample size or significance threshold.

Three stopping events must remain separate: stopping collection at its predefined budget or window, stopping computation for invalid inputs or exhausted resources, and stopping an inference because evidence does not support the proposed transfer. Amendments to the collection plan must be retained. In particular, the synthetic cohort size in Section 7.4 is an authored fixture, not a power calculation or evidence of measurement precision.

## 6. A scoped computational realization

The theory is broader than the executable prototype: one investor, one startup, one nominal currency, monthly steps, a recurring-customer operating adapter, supplied parameters, specified financing, and separate cash receipts and residual claims. It does not derive founder skill, usefulness, or demand from language. This section identifies the route from local operating assumptions to investor exposure.

### 6.1 Acquisition, continuity, and delivery

Let M be remaining distinct prospects, A acquisition spend, c cost per qualified contact, q paid conversion, h monthly customer churn, and K simultaneous billable capacity. With N previous customers:

$$
L_t=\min(M_t,A_t/c_t),\qquad N_t^{ret}=N_{t-1}(1-h_t). \tag{4a}
$$

$$
N_t^{new}=\min(L_tq_t,\max(0,K_t-N_t^{ret})),\quad N_t=N_t^{ret}+N_t^{new},\quad M_{t+1}=M_t-L_t. \tag{4b}
$$

Churn precedes additions; all resulting customers receive a full month of billing. Counts may be fractional deterministic scenario means. Excess demand does not become a backlog. Spend occurs even when prospects or capacity bind, and parameters are fixed within each scenario. These are declared conventions, not general adoption laws. The state-transition proposal in Equation (3) is not implemented by Equation (4).

### 6.2 Cash, continuation, and financing

With collected monthly price p, variable cost v, fixed cost F, financing proceeds B, capex X, cash taxes Tax, and working-capital increase W, provisional company cash is:

$$
C_t^*=C_{t-1}+B_t+N_t(p_t-v_t)-F_t-A_t-X_t-Tax_t-W_t. \tag{5}
$$

Cash remains with the company until a modeled liquidity event. Negative provisional cash stops the path, sets actual cash to zero, and records the shortfall as unpaid obligations ahead of equity. No later round repairs an already closed path. Monthly accounting does not prove intramonth solvency. Acquisition cost per new customer is unavailable when there are no acquisitions; a contribution-based break-even customer count requires positive unit contribution and a declared cost boundary.

At entry, ownership is the investor subscription divided by pre-money value plus total primary raise. For a later same-price common round, with old fraction a, pre-money value Vpre, investor subscription J, and company raise B:

$$
a_{t+}=(a_{t-}V_{pre,t}+J_t)/(V_{pre,t}+B_t). \tag{6}
$$

This excludes option-pool changes, secondary sales, and convertibles. A maintained fraction requires a matching subscription. Contracts can change allocation, so ownership percentage alone is insufficient for every security.

### 6.3 Enterprise value, equity, and receipts

Separate operating enterprise value EV, cash, debt, unpaid obligations, transaction costs, and distributable equity [4]:

$$
E_T=\max(0,EV_T+C_T-Debt_T-Unpaid_T-ExitCost_T). \tag{7}
$$

The sale illustration assumes a multiple of annualized final-month revenue to calculate EV; this is a supplied valuation assumption, not inferred fair value. Failure uses a supplied realizable operating-asset value. Common equity receives its fraction of the pool. A restricted alternative allows one preferred holder over otherwise common equity, choosing a nonparticipating preference versus conversion or taking an uncapped participating claim. Subsequent financing in preferred mode is rejected. This is not a general multi-class waterfall.

Investor cash flow is receipts less subscriptions, fees, administration cash, and investor tax. Let O be all investor cash outflows and R actual receipts:

$$
ROI_{cash}=(R-O)/O,\qquad MOIC_{principal}=R/\sum_t J_t. \tag{8a}
$$

$$
NPV_{cash}(r)=\sum_t CF_t/(1+r)^{t/12}. \tag{8b}
$$

The named MOIC denominator excludes fees, while cash ROI includes them. A no-exit claim remains an unrealized mark; adding its discounted value to NPV does not make it liquid. Annual IRR is reported only for a supported conventional sign sequence, and scenario IRRs are not averaged. Hours remain separate unless an explicit opportunity value is provided. An unknown time value does not become zero. Do not charge the same capital opportunity return both separately and through discounting. Guarantees and other unsupported resources require explicit adapters.

### 6.4 Conditional risk and inverse questions

For mutually exclusive and exhaustive joint scenarios with supplied justified weights:

$$
\mathbb{E}[NPV]=\sum_s p_sNPV_s,\qquad p_s\geq0,\quad\sum_s p_s=1. \tag{9}
$$

Absent complete weights, weighted outputs remain unavailable. Cash unrecovered at the horizon differs from known permanent loss and unresolved no-exit claims. A scenario range is not a confidence interval. Tail summaries under chosen weights are not calibrated loss forecasts. Omitted states and incorrect dependence can invalidate precise-looking numbers.

For one common-equity ticket at hypothetical post-money entry Vpost, fraction d of original ownership retained, holding period T years, annual target r, and no other cash flows:

$$
E_T^*=V_{post}(1+r)^T/d. \tag{10}
$$

Equating discounted terminal proceeds to the ticket yields this required exit-equity pool. It is a threshold under assumptions, not a prediction or company valuation. The chosen hurdle is not automatically a justified cost of capital. Other rights, fees, or contributions require the complete cash and allocation schedule.

## 7. Evaluation I: computational and structural checks

### 7.1 Specification is not implementation

The original source remains unchanged. The new theory map supplies twelve groups, measurement definitions, cross-group dependencies, and candidate routes to numerical inputs. It does not estimate those inputs automatically. The narrower engine has 11 system nodes, 37 numeric leaves, and eight formula groups. Its evidence validator is separately callable. Section 7.4 adds one explicit conversion bridge; general evidence-to-scenario binding remains unimplemented.

Structural checks verify identifiers, references, group coverage, and preservation of the original source. These checks can reveal broken links or unmapped source rows; they do not establish semantic adequacy or completeness for every business. Counts describe authored artifacts, not learned concepts or empirical results. The three potential layers are theoretical outputs; only their supported computational descendants are numerical here.

### 7.2 Four synthetic investment paths

The synthetic example uses USD, an initial investor subscription and company raise of 200,000, a pre-money value of 800,000, an investor fee of 5,000, and administration cash of 300 monthly. Three paths include a month-12 round: the investor adds 50,000 within a 500,000 raise at 1.5 million pre-money, moving ownership from 20% to 17.5%. The weak-demand path has no later funding. All operating and exit assumptions are preserved in the input file.

**Table 3. Synthetic examples, not observed investment outcomes.** Amounts are USD thousands, rounded to two decimals. Cash-only NPV uses a supplied 15% annual hurdle.

| Path and end month | All cash out | Cash received | Cash-only NPV | Unrealized claim |
|---|---:|---:|---:|---:|
| Weak demand / 16 | 209.80 | 1.18 | -208.38 | 0.00 |
| Base sale / 60 | 273.00 | 719.09 | 96.16 | 0.00 |
| Strong sale / 60 | 273.00 | 6,200.55 | 2,821.41 | 0.00 |
| No exit / 60 | 273.00 | 0.00 | -261.35 | 719.09 |

The no-exit and base-sale paths share operating assumptions but differ in liquidity. No receipts do not establish a worthless residual claim. The weak-demand path closes at month 16 when it cannot meet obligations; a fictitious rescue is not inserted. These examples discriminate computational behaviors, not empirical startup failure frequencies.

![Synthetic company cash trajectories](figures/synthetic-cash.png)

*Figure 4. Synthetic closing company cash. The base path includes supplied funding at month 12; the weak path has none and stops at month 16. Company cash is not an investor receipt. Different joint operating assumptions also apply, so this is not an identified causal effect of financing alone.*

Illustrative weights of 0.35, 0.35, 0.20, and 0.10 demonstrate aggregation. They imply 45% mass with cash unrecovered at the horizon and permanent-loss bounds of 35% to 45%; the no-exit state accounts for the unresolved mass. These are consequences of chosen weights, not estimated investment risks. Fifteen one-input-at-a-time sensitivity cases explore conditional changes around the base path, not causal effects or a joint distribution.

### 7.3 Verification boundary

The 28 existing software tests cover financing versus revenue, company versus investor cash, supported dilution, restricted preferred allocation, closure before later funding, missing and invalid inputs, unsupported fields, incomplete probabilities, and eligible IRR computation. Cash and equity allocations reconcile within scope. Passing tests establishes tested software behavior, not the truth of business assumptions.

The separately labeled reverse-hurdle case contains 36 configurations, each checked against its closed form and a zero NPV at the chosen target, with a USD 1 million ticket and absolute residual tolerance below USD 0.0000001. Three receipt/IRR examples match the two-flow expression. Another 108 comparisons verify the stated monotonic relationships. No P1-P4 experiment, forecasting backtest, or controlled comparison with another investment framework was performed.

### 7.4 An executed synthetic measurement-to-cash chain

The earlier scenarios start with supplied parameters. This additional teaching chain makes one transition explicit: a proposed product or education change leads to a measurement definition, a checked conversion binding, an operating path and an investor cash result. All counts, costs, terms and exit assumptions are synthetic. No participants were recruited, no company supplied measurements, and no effect was estimated from observed data.

The baseline contains 80 paid accounts among 1,000 unique qualified first contacts; the variant contains 110 among 1,000. Both use the same invented segment, first-contact definition and 30-day window. The direct counting operation gives 0.08 and 0.11. Records remain assumed, synthetic and D2 for the unavailable real target; Q1 describes the intended measurement operation. Computability does not turn them into D0 observations of a business.

The bridge checks numerator/denominator consistency, a positive denominator, fraction units, definition, segment, window and provenance. It rejects a 90-day or trial-based record and rejects relabeling the fixture as observed. A separate binding states the unverified assumption that the rate transfers to each monthly acquisition cohort. Same-month billing is an additional timing approximation. Neither acceptance by this bridge nor the difference of three percentage points establishes a causal effect or sustained retention.

The three variants inherit the base-sale terms and operating assumptions in Section 7.2. Acquisition spend is USD 5,000 monthly, cost per qualified contact is USD 20, monthly price is USD 100, variable cost is USD 25 per customer, and churn is 3%. Fixed cost is USD 12,000 for baseline, 28,000 for the expensive variant and 14,000 for a manually proposed revision. The intervention's recurring delivery burden is assigned to fixed cost; it is not charged again as acquisition spend. The full fixture preserves the remaining assumptions and all monthly traces. No scenario probabilities are supplied.

**Table 4. Synthetic measurement-to-cash outputs.** Conditional model results, with cash NPV discounted at the supplied 15% annual rate. The counts and costs are authored assumptions.

| Variant | Paid fraction | End month | Receipt, USD | Cash NPV, USD |
|---|---:|---:|---:|---:|
| Baseline | 0.08 | 60 | 719,087.00 | 96,158.58 |
| Expensive variant | 0.11 | 11 | 0.00 | -208,079.35 |
| Revised variant | 0.11 | 60 | 982,159.43 | 226,952.07 |

The expensive variant reaches the cash-failure boundary before the scheduled month-12 financing. Its better assumed conversion does not compensate for the specified delivery burden. Removing that cost increase makes the same conversion path survive to month 60 with positive cash NPV. This omission test distinguishes a seed-only story from the resource-dependent conclusion. It does not show that any actual intervention has these costs or outcomes.

The failure example was constructed exploratorily. An initial fixed cost of 20,000 did not produce failure. Subsequent checks at 22,000 and 25,000 also survived; 28,000 failed at month 11 and 30,000 at month 9. These checks are retained in the result artifact. Selecting 28,000 provides a transparent counterexample to the sufficiency of conversion alone, not a preregistered empirical finding or an estimated failure threshold for a real company.

The revision log records the mismatch, adds the missing cost dependency, proposes cheaper delivery and reruns the model. Keeping conversion at 0.11 after reducing cost is still an assumption. The next discriminating observation would test whether conversion and accepted quality persist under that changed process. The revision is authored manually; no autonomous learning or real improvement is demonstrated.

Seven additional tests check this integration and rejection behavior, including the misleading conclusion when cost is omitted, mismatched records, inconsistent counts, absent transfer assumptions and attempted conversion of synthetic assumptions into observations. Together with the existing 28 financial tests, 35 tests pass. This count describes the test suite, not coverage of every theoretical mechanism. The three profile slices contain assumed conversion, conditional survival and conditional investor receipts; missing causal effect, retention evidence and real probabilities remain explicit.

## 8. Evaluation II: Discovery Loop as an application

Discovery Loop is a worked application, not the theoretical object from which the entire framework is inferred. Its launch announcement describes automating experiments, initially in machine learning research and engineering [5]. The review covered company announcements and financing/valuation reporting, with an evidence cutoff of 8 December 2026. No private financial statements, cap table, customer records, or independent technical replication were available to this review.

The company reports a closed USD 1.2 billion seed round, 43 team members, more than 5,000 automated loops, and at least 10x productivity per person [6]. These are attributed statements, not independently verified performance or commercial results. Historical reports describe valuation discussions around USD 10 billion and USD 50 billion [7]; a later secondary account disputes the latter without providing a confirmed replacement [8]. Neither establishes an executed price or its pre-/post-money basis.

The framework preserves missing links: accepted technical output is not activity volume; interest is not a paid contract; funding announced is not unrestricted cash remaining; and a financing total is not a holder's receipt. Contract terms, commercial cash flows, compute and payroll spending, and probabilities were not established in the reviewed corpus. This bounded finding does not assert that such information is absent privately or everywhere publicly.

**Table 5. Application by theoretical layer.** The table reports evidence readiness, not company quality.

| Layer | What can be described | What remains unresolved |
|---|---|---|
| Seed | Research direction and attributed activity. | Accepted useful results, baselines, external transfer, and all-in cost. |
| Growth | Reported financing and team; possible commercial branches. | Collection, delivery economics, cash, commitments, and replication behavior. |
| Harvest | Conditional arithmetic under hypothetical terms. | Confirmed entry, class rights, future dilution, liquidity, and calibrated probabilities. |

The recurring-customer adapter cannot automatically represent an internal research laboratory, licensing business, or project service. No company fair value, expected ROI, or loss probability is therefore produced. The case instead computes thresholds over hypothetical post-money entries of USD 10, 25, and 50 billion; five- and eight-year horizons; 15% and 25% annual targets; and 0.50, 0.70, and 1.00 retention fractions. The middle entry is an analyst-selected sensitivity, and none is a verified transaction value.

**Table 6. Conditional required exit equity.** Five years, 25% annual target; USD billions. Requirements under Equation (10), not predicted exits or fair-value estimates.

| Assumed entry post-money | Retain 100% | Retain 70% | Retain 50% |
|---|---:|---:|---:|
| 10 | 30.52 | 43.60 | 61.04 |
| 25 | 76.29 | 108.99 | 152.59 |
| 50 | 152.59 | 217.98 | 305.18 |

This application tests whether the workflow can preserve unavailable information while producing a conditional question. It does not validate causal mechanisms or determine investment attractiveness. Its next measurements follow the missing contracts, accepted-result economics, commercial transactions, and cash commitments.

## 9. Discussion and development priorities

The central discipline is to make the route from idea to investor outcome explicit. The three layers prevent a technical claim from silently becoming a financial claim. Recursion expands labels into processes and observations; the evidence contract separates observed quantities, assumptions, and inference. These are proposed modeling advantages, not measured improvements in analyst performance.

Coverage is not completeness. The twelve groups are an organizing map, not proof that every relevant variable has been enumerated. The 42 measurement leaves are illustrative stopping points. Industry, business model, stage, contract, and investor purpose may require different or deeper decomposition. No universal formula is claimed to capture startup potential.

The implementation is narrower than the theory. Endogenous demand formation, founder learning, team coordination, quality at scale, competitive dynamics, adaptive capital allocation, general instruments, portfolio dependence, and general automatic evidence binding remain unimplemented. Behavioral inputs and weights are supplied. There is no autonomous learner, calibrated success model, or demonstrated investment advantage. Correct arithmetic can coexist with incorrect forecasts.

The next empirical study should choose a bounded use case with obtainable observations and actual terms. Run the relevant P1-P4 protocol, predefine practical acceptance criteria, preserve failures, and test transfer to another task, cohort, operator, or period. Bind evidence only to parameters it can support. Compare whether the framework helps analysts identify missing dependencies or accounting errors against an appropriate baseline. A return-performance claim requires a separate longitudinal study with selection and market conditions addressed.

The present output is a structured seed profile, a conditional growth model, and an investor-specific harvest profile, accompanied by missing measurements. It asks what is committed, what might be received, what can be lost, and when, without compressing the answer into an unsupported invest/reject instruction.

### 9.1 Relation to existing modeling practices

The Business Model Canvas organizes a simplified business representation through nine building blocks, including customers, value proposition, channels, resources, activities, partners, revenues and costs [9]. Those concerns overlap several inquiry groups here. NSF I-Corps emphasizes experiential customer discovery when exploring commercial opportunities [10]; the proposed demand protocols share an interest in confronting assumptions with external evidence. These are related practices, not weak baselines presumed incapable of rigorous analysis.

The present proposal makes an explicit chain from inquiry and measurement definitions to resource transformation, contractual allocation and investor-specific cash. It uses established financial identities [2,4] and does not replace customer discovery, business-model design or contract analysis. Whether this organization improves completeness, analyst agreement or decision quality relative to those practices has not been tested. The comparison positions the intended use; it is not a systematic review or evidence of novelty or superiority.

### 9.2 Sufficiency depends on the claim

A conceptual exposition is sufficient only when its objects, distinctions, relationships, conditions and source lineage are explained. An operational specification additionally needs records another analyst can instantiate, explicit rejection rules and a complete path through the claimed mechanism. A tested implementation additionally needs execution and discriminating tests for the supported path. Empirical validation requires suitable actual observations, uncertainty, transfer checks and a design that supports the claimed inference. These are separate gates; many completed headings cannot compensate for a missing dependency required by a conclusion.

An audit of the previous manuscript found that twelve headings and 42 illustrative leaves did not account for every source inquiry, and that the process sketches omitted important contract fields. The source ledger, Section 5.4, the operational supplement and the executed teaching chain repair traceability and one missing transition. They do not complete the entire twelve-group implementation. The source's broader requests for automatic missing-data handling, configurable hypotheses and general evidence binding remain development work.

For this working paper, the defensible claim is a traceable proposed method plus a bounded computational demonstration. A claim of a complete general investment harness or validated investment advantage would remain insufficiently supported. An appropriate next usability study would compare analysts under equal information and time, using an independently prepared reference to identify missed dependencies and accounting mistakes. It must predefine cases, outcomes, sample rationale and uncertainty analysis. A longitudinal forecasting or investment-return claim requires a separate study. Neither has been performed here.

### Authorship, scope, and reproducibility

Kevin T.N supplied the original conceptual framework and directed development. AI assistance supported decomposition, implementation, research synthesis, numerical checks, and document preparation. The framework is the main subject; synthetic cases test computation, and Discovery Loop is a public-evidence application. Proposed measurement protocols are not reported as completed empirical studies.

The companion package preserves the original concept, theory-process registry, numeric registry, synthetic inputs and outputs, and public-source ledger. From the project root:

```text
python tools/build_theory.py
python audit/build_source_ledger.py
python -m unittest discover -s tests -v
python tools/run_analysis.py
python cases/teaching-chain/build_case.py
python cases/discovery-loop/2026-12-08/build_case.py
python paper/build_paper.py
python paper/verify_paper.py
```

Markdown is the prose source; figures and PDF are built from it and saved outputs. Provenance identifies input and engine revisions. Reproducible arithmetic does not reproduce a changing web search or establish external validity. The earlier case-centered manuscript is retained as a historical artifact; this version replaces it as the main paper.

## Appendix A. Preserving detail without forcing a universal score

The source inventory retains original wording and source lines in JSON, with an English operational prompt for each inquiry row. It is a companion to the paper, not a claim that every quantity has data. The general process and measurement contracts must still be instantiated for each case. Several easily compressed details illustrate why the ledger matters.

**Founder forecasting and correction.** Archive a forecast before its outcome, with target, horizon, information set and units. Compare forecast and outcome only under compatible definitions. Repeated probabilistic forecasts may support calibration analysis; a single successful guess does not. Correction requires detection time, repair cost, changed procedure and a subsequent test. These records are absent from the financial adapter, so no founder-calibration score is calculated.

**Standardization and automation.** Define the inventory of eligible processes before reporting a fraction. Standardized processes divided by eligible processes and automated processes divided by eligible processes answer different questions. A workload-weighted fraction requires declared weights. Neither fraction alone establishes quality, resilience or scalability. Replication still needs setup cost, ramp time, support burden, accepted output and recovery behavior.

**Market and temporal scope.** Population, annual transaction value, market growth, frequency of need, frequency of use, affordability and willingness to pay are separate records. Current behavior and future market direction have different evidence status. Conversion latency includes nonconverters and censoring rather than only successful buyers. Funding, replenishment, replacement and benefit arrival must be compared with the dates of obligations.

**Contracts, noncash resources and context.** Record technology, labor, assets and access by availability, quantity and obligation before assigning money values. Governance, veto, reporting, milestone and risk-allocation clauses remain structured terms. Unknown guarantees or unsupported security classes block claims about the full investor loss profile. Compliance and cultural fit require activity-specific obligations or behavioral observations, not generic national scores. Shared suppliers and platforms create joint dependencies, not independent risks because they occupy separate rows.

## Appendix B. Local metric definitions and profile requirements

Conversion is converted eligible units divided by the defined predecessor cohort. Retention is original eligible cohort members meeting the stated activity criterion at a specified age divided by the original eligible cohort. These ratios require a positive denominator and explicit treatment of exclusions and loss to follow-up. A paid conversion fraction, a trial fraction and a renewal fraction are not interchangeable.

CAC is attributable acquisition expense divided by corresponding new customers. Education cost per acquired customer uses a declared attribution boundary and must not be added a second time if already inside CAC. Contribution is revenue less the variable costs defined for that purpose. Under constant per-period revenue, positive constant churn, no expansion and no discounting, revenue LTV is a limiting geometric-sum approximation; replacing revenue with contribution gives a different approximation. These assumptions do not hold automatically, so a dated cohort cash model is preferred when collection, churn or service cost changes. No LTV estimate is produced for the public company case.

Simple runway is unrestricted cash divided by positive, approximately stationary net burn. If burn is zero, negative or changing, use a dated cash path rather than a misleading quotient. Operating break-even, company cash survival, investor cash payback and independent operation have distinct acceptance conditions. One does not establish the others.

Each profile requires scope, claim, supporting records, assumptions, counterevidence, unresolved dependencies and the next observation. The seed profile includes arrangement, reference task, baseline and outcome vector. Growth includes dated resources, operations, quality, capacity, dependencies and replication evidence. Harvest includes investor commitments, rights, priority, dilution, dated receipts, illiquidity and a stated probability basis or its absence. The teaching example fills only a bounded slice of each; a complete real assessment would need substantially more evidence.

## References

[1] Kevin T.N (2026). *Startup Investment Framework: A Conceptual Map of Startup Potential from the Investor's Position.* Version 0.1. Original Vietnamese conceptual document, preserved in the companion package. Source of the three layers, planting analogy, twelve groups, and Q/D distinctions.

[2] Damodaran, A. (2009, May). *Valuing Young, Start-up and Growth Companies: Estimation Issues and Valuation Challenges.* NYU Stern School of Business. Working paper, especially pp. 2-8. [Source](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/younggrowth.pdf).

[3] National Venture Capital Association (n.d.). *Model Legal Documents.* Document collection and explanatory landing page, not the terms of any analyzed company's actual contract. [Source](https://nvca.org/model-legal-documents/).

[4] Damodaran, A. (n.d.). *Valuing a Company with Cash.* NYU Stern School of Business. Teaching note on operating assets, cash, debt, and equity. [Source](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/cash.htm).

[5] Dean, J. (2026, August 5). *Announcing Discovery Loop.* Discovery Loop. Primary announcement. [Source](https://www.discoveryloop.com/blog/announcing-discovery-loop/).

[6] Dean, J. (2026, December 2). *Our Seed Round.* Discovery Loop. Primary company update; performance remains self-reported. [Source](https://www.discoveryloop.com/blog/our-seed-round/).

[7] Reuters (2026, September 11). *AI startup Discovery Loop seeks around $50 billion valuation, Business Insider reports.* CNA. Reports negotiations rather than confirmed terms. [Source](https://www.channelnewsasia.com/business/ai-startup-discovery-loop-seeks-around-50-billion-valuation-business-insider-reports-6379771).

[8] Juricic, L. (2026, December 2). *Former Google chief scientist Jeff Dean raises $1.2 billion for AI startup - FT.* Investing.com. Secondary account; the FT original was not directly reviewed. [Source](https://ca.investing.com/news/stock-market-news/former-google-chief-scientist-jeff-dean-raises-12-billion-for-ai-startup--ft-4991211).

[9] Osterwalder, A. (n.d.). *What Is a Business Model?* Strategyzer. Explanation of the Business Model Canvas and its nine building blocks. [Source](https://www.strategyzer.com/library/what-is-a-business-model).

[10] National Science Foundation (n.d.). *FAQ: I-Corps Team Solicitation.* Program description and curriculum guidance. [Source](https://www.nsf.gov/funding/information/faq-i-corpstm-team-solicitation).

Web sources accessed or rechecked on 8 December 2026. These references position the conceptual and financial scope; they are not a systematic review establishing novelty or superiority.
