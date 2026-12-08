# Operational specification supplement

Version 3.0, 8 December 2026. A proposed reusable protocol with one bounded,
executable synthetic example. It is not an implemented general-purpose analysis
platform or an empirically validated investment method.

## 1. Scope before decomposition

Create a model-instance record with: case ID and version; investor purpose and
resource/loss/liquidity constraints; company and product boundary; customer unit;
business-model branch; currency and price basis; horizon and time step; jurisdiction;
contract/security; included entities; excluded branches and their consequences;
decision-relevant outputs; author, reviewer and evidence cutoff.

An exclusion is acceptable only if its effect on the requested conclusion is
stated. A missing ownership contract blocks a numeric investor allocation. It does
not block a product task comparison. An unknown acquisition rate blocks a forecast
using that rate; it does not prevent calculation of the break-even rate required.

## 2. Source inquiry to executable leaf

Use SOURCE_INVENTORY.json to identify source questions. A compound source row must
be split into atomic records when its quantities have different units, evidence,
timing or causal roles. Each atomic record retains its source-row IDs. Reuse an
entity ID when the same expense or resource appears in more than one group.

For each item record one disposition: measured; supplied assumption; structured
contractual fact; missing and blocking; deferred with consequence; or not applicable
with reason. A label is not a measurement. A blank is not a zero. A documented
deferral is traceable but does not become a completed mechanism.

Stop decomposing a branch only when its next use has an operational definition,
compatible input/output units and timing, an evidence or assumption record, and
a justified transformation; or explicitly stop it as unresolved. The stopping
depth depends on the analyst's question, available observations and acceptable
resolution. It is not fixed by the number of groups, formulas or pages.

## 3. Process and relationship cards

| Field | Required content |
|---|---|
| Identity | Process ID, version, source inquiry IDs, parent goal, predecessor and successor. |
| Trigger and boundary | Entry event, entity/cohort, time window, conditions and resources. |
| Inputs | Typed records with units, identities, provenance and uncertainty. |
| Transformation | Rule or mechanism hypothesis; relevant alternative explanations. |
| Outputs | Accepted state change and observable artifacts, including failure records. |
| Responsibility | Operator, reviewer and who may revise the definition. |
| Acceptance | Practical threshold, evidence required and compatible downstream use. |
| Failure | Invalid-input behavior, resource stop, contradiction and reopen conditions. |
| Revision | Old and new version, reason, retained evidence and next discriminating test. |

A relationship card separately records origin and destination, relation type
(definition/accounting identity, hypothesis, estimate or supplied assumption),
direction, lag, shared causes, applicability conditions and switch-off semantics.
Disabling a hypothesis must replace or block the dependent quantity, not silently
set it to zero. The current engine does not implement a general graph switchboard.

### Filled process card: conversion binding

ID B-conversion-v1; source G02-12 and G07-02; parent goal: trace a product change
to conditional investor exposure; predecessor: a conversion record; successor:
the monthly acquisition adapter. Trigger: a selected scenario requests conversion.
Operator/reviewer: analyst running and inspecting the synthetic fixture.

Inputs: unique paid accounts, unique qualified first contacts, identical segment,
definition and 30-day window, provenance, assumed/synthetic status and an explicit
monthly-transfer assumption. Transformation: divide paid by contacts after checking
positive denominator, count consistency and compatibility. Output: a fraction bound
only to operating.conversion. Acceptance: all checks pass; no claim of actual demand.

Failure: reject mismatched percent/fraction units, 90-day windows, other cohorts,
trial definitions, inconsistent counts, missing provenance or a fixture presented
as observed. Reopen if the actual offer, segment, conversion delay or delivery
process changes. Revision must retain the old record and retest conversion rather
than silently carry forward a favorable number. The code enforces these bounded
checks; analyst responsibility and future remeasurement are not automated.

## 4. Measurement and binding records

A measurement record includes ID/version, entity, source inquiry, definition,
quantity/unit/currency, comparison frame, cohort, window, numerator/denominator,
sample and missingness, date, source and method, Q route, D availability, observed/
assumed/forecast/missing status, uncertainty and limitations. Structured terms can
retain text or enumerated values instead of a numeric score. A typed measure still
requires a valid measurement design; provenance alone cannot establish validity.

A binding record includes measurement ID/version, destination parameter, conversion
rule, domain/range checks, cohort and temporal compatibility, transfer assumptions,
author/reviewer and invalidation trigger. Preserve input and engine hashes at run
time. The synthetic bridge checks one conversion definition; all other financial
inputs remain supplied assumptions. It is not automatic evidence binding for 89 rows.

Accepted example: 80/1000 paid first contacts in a 30-day synthetic cohort becomes
0.08 only after those fields are checked. Rejected example: 80/1000 trials over
90 days cannot be used as paid monthly conversion. A successful bridge check does
not establish representativeness, stationarity or an intervention's causal effect.

The synthetic records use Q1 to describe the intended direct counting operation,
assumed status and D2 for the unavailable real target. The computable fixture is
not real D0 business evidence. Real observations require their own design and data.

## 5. Experiment protocol and stopping rules

Before data collection, record: question and mechanism; baseline and alternative;
unit of assignment/analysis; population; eligibility; intervention; allocation;
primary outcome and practical threshold; secondary outcomes; cost and time limits;
measurement windows; expected attrition; sample-size rationale; confounders;
analysis plan; uncertainty method; stopping rule; safety/operational constraints;
holdout/transfer condition; and decision/revision rule. Unknown design inputs remain
open and block declaring a protocol ready. This supplement does not choose a
universal sample size or significance threshold.

P1 compares components and arrangements on matched tasks. P2 compares information
or experience interventions and tracks paid behavior and later retention. P3
evaluates execution and transfer with declared assistance. P4 evaluates replication
and recovery under a specified disruption/load. Each requires its own filled card;
none has been run on real participants here. The synthetic cohort size of 1000 is
an authored number, not a power calculation or evidence of precision.

Stop collection at its predefined budget/window unless a documented amendment is
needed; preserve the amendment rather than selecting a favorable endpoint. Stop
model execution when required inputs are invalid or the operating rule fails.
Stop an inference when the evidence does not support the requested transfer.
Those are different stopping events.

## 6. Three output profiles

Every profile has ID/version, scope, as-of date, claim, supporting record IDs,
assumptions, counterevidence, unresolved dependencies and next observation.

| Profile | Required substantive fields |
|---|---|
| Seed | Components/arrangement; reference task; baseline; outcome vector; usefulness and substitution evidence; transfer limits; unmet measurements. |
| Growth | Resources and dated availability; production/distribution mechanism; quality/capacity; cash-survival path; bottlenecks; coordination/dependencies; replication/recovery evidence. |
| Harvest | Investor cash and noncash commitments; rights/priority; dilution; receipt schedule; cash-only and marked outcomes; downside/illiquidity; probability basis or absence. |

The executable teaching profiles populate only conversion, conditional survival,
and cash outcomes; unknown causal effect, retention evidence and real probabilities
remain absent. Their full inputs and monthly traces accompany them. A partial
profile is explicitly partial, not a completed assessment of all fields above.

## 7. Review and revision

Check conservation and overlap before inference: company financing is not revenue;
company cash is not investor cash; the same education expense is not both added to
CAC and charged again as a distinct acquisition expense; shared resource identities
are not independent effects. Unsupported links enter a gap queue with downstream
impact, proposed measurement, acquisition cost/time if known and a reasoned priority.
This queue is a proposed record format; no automatic priority optimizer exists.

For a mismatch, record the failed prediction, initial assumptions, observed or
synthetic status, candidate explanations, proposed change and next test. Retain
negative results. A revision improves the model only if later evidence supports
that claim; an edited diagram or favorable rerun is not sufficient. The teaching
example's cheaper process is a manual proposal that still needs validation.
