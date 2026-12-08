"""Export authored theory-process sketches, not fitted or autonomous mechanisms."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
groups=[]

def group(gid,name,layer,section,processes,leaves,measurement,bridge,gap):
    groups.append(dict(id=gid,name=name,layer=layer,original_section=section,
        processes=[dict(id=f'{gid}.{i+1}',input=a,transformation=b,output=c,
                        status='theoretical_contract_not_empirically_validated')
                   for i,(a,b,c) in enumerate(processes)],
        measurement_leaves=[dict(name=n,unit=u,definition=d) for n,u,d in leaves],
        measurement_plan=measurement,adapter_bindings=bridge,unimplemented_or_unidentified=gap))

group('seed','Seed and product composition','seed','3; 5.1',[
 ('Reference tasks and existing solutions','Choose the comparison frame and invariant functions','Baseline and component ontology'),
 ('Components, interfaces and ordering','Construct component and arrangement variants','Versioned candidate configurations'),
 ('Candidate configurations and matched tasks','Compare quality, adoption, cost and time','Outcome vector and conditional differences')],[
 ('accepted_quality','task-specific unit','A declared task outcome, not a novelty rating'),
 ('trial_conversion','fraction','Eligible exposed units that complete a defined trial'),
 ('retention','fraction/cohort/window','Original eligible cohort meeting the activity criterion'),
 ('integration_cost','currency/configuration','Full cost of connecting and maintaining the variant')],
 'P1: compare baseline, component addition and reordered composition under controlled allocation; preserve failures.',
 ['operating.conversion','operating.monthly_churn','operating.variable_cost_per_customer'],
 'No executable product-composition generator or causal effect estimator; no originality-to-value multiplier.')
group('market','Market and demand development','seed and growth','4; 5.2',[
 ('Population definition and reachable segment','Separate need, awareness, access and budget','Eligible segment with explicit exclusions'),
 ('Information or experience intervention','Test changes in comprehension and trial behavior','Measured state transitions and intervention cost'),
 ('Offer, price and trial experience','Observe purchase or nonpurchase under actual constraints','Paid adoption and collection timing'),
 ('Use history and alternatives','Observe retention, exit and return over a fixed window','Cohort transitions, not an inevitable funnel')],[
 ('eligible_population','person or organization','Reachable qualified units under the stated segment'),
 ('state_transition','fraction/origin-state/window','Destination count divided by eligible origin-state count'),
 ('education_cost','currency/assigned unit','Attributed intervention spending; shared CAC costs counted once'),
 ('conversion_delay','day','Time from assigned intervention or offer to defined event')],
 'P2: randomize at a feasible unit, record baseline state, paid behavior and delayed retention; account for spillovers.',
 ['operating.eligible_prospects','operating.conversion','operating.monthly_churn','operating.monthly_price'],
 'Latent-need identification and endogenous education/price response are not implemented.')
group('capital','Capital and contractual mechanism','growth and harvest','5.3',[
 ('Investor constraints and proposed contribution','Specify dated cash and noncash obligations','Commitment schedule with limits'),
 ('Contract and fully diluted cap table','Apply issuance and subscription terms','Ownership and governance rights'),
 ('Milestone evidence and financing conditions','Determine eligibility for the next tranche','Conditional financing event or no financing'),
 ('Distributable pool and class rights','Apply claim seniority and distribution rules','Holder-specific receipt and residual claim')],[
 ('subscription','currency/event','Actual primary cash supplied by the focal investor'),
 ('ownership','fraction/fully diluted basis','Holder entitlement after the stated issuance'),
 ('milestone_date','date','Evidence-conditioned release point, not automatic cash availability'),
 ('noncash_commitment','typed resource unit','Hours, assets or guarantees retained separately until priced')],
 'Reconcile signed terms, cap table and payment ledger; stress delayed or refused follow-on funding.',
 ['terms.initial_investment','terms.initial_pre_money','round.company_raise','round.investor_subscription','terms.preference_multiple'],
 'Adaptive tranche policy, governance effects, guarantees and multi-class instruments remain open.')
group('founder','Founder execution and correction','growth','5.4',[
 ('Bounded task, resources and acceptance criterion','Plan and execute with observable decisions','Accepted output, cost and delay'),
 ('Observed mismatch and available feedback','Revise the process and retest on another task','Correction trace and transfer evidence'),
 ('Documented process and reduced founder involvement','Transfer a function to another operator','Continuity or measured dependency')],[
 ('accepted_completion','fraction/declared tasks','Accepted tasks divided by all assigned eligible tasks'),
 ('correction_latency','day/mismatch','Time to a verified correction, not a claim of learning'),
 ('transfer_quality','task-specific unit','Successor output under documented assistance limits')],
 'P3: standardize task constraints, retain attempt logs, use held-out transfer tasks, record assistance and prior familiarity.',
 ['operating.capacity','operating.fixed_cost'],
 'Founder ability is not inferred from a title; skill-to-parameter causal binding is unimplemented.')
group('team','Team coordination and continuity','growth','5.5',[
 ('Roles, tasks and capacity requirements','Recruit, onboard and assign work','Available role coverage and onboarding cost'),
 ('Interdependent tasks and interfaces','Coordinate execution and quality control','Team-level accepted throughput and rework'),
 ('Turnover or key-person absence','Replace roles and transfer retained knowledge','Restored capability and downtime')],[
 ('accepted_throughput','accepted unit/period','Team output after quality checks'),
 ('coordination_load','hour/period','Meeting, handoff and rework time within a declared boundary'),
 ('replacement_delay','day/role','Time until replacement independently satisfies acceptance')],
 'Compare team configurations at matched task mix; do not sum individual ratings or ignore coordination cost.',
 ['operating.capacity','operating.fixed_cost','operating.variable_cost_per_customer'],
 'Recruitment dynamics, correlated absence and changing coordination costs are not modeled endogenously.')
group('production','Production and reproducibility','growth','5.6',[
 ('Inputs, labor, technology and quality requirements','Transform resources into deliverables','Attempted output and resource consumption'),
 ('Attempted output and acceptance criteria','Inspect, reject, rework or accept','Useful deliverable count and failure cost'),
 ('Load and equipment/process state','Maintain, replicate or expand capacity','Quality-preserving capacity and investment need')],[
 ('accepted_yield','fraction/attempt','Accepted units divided by all attempts under the same definition'),
 ('all_in_unit_cost','currency/accepted unit','Nonoverlapping resource costs divided by accepted output'),
 ('capacity','accepted unit/period','Sustainable throughput at the stated quality and load'),
 ('maintenance_delay','day/event','Unavailable production time during repair or upgrade')],
 'Retain failed attempts; test load and quality jointly; do not divide by zero accepted units.',
 ['operating.capacity','operating.variable_cost_per_customer','operating.monthly_capex'],
 'Inventory, yield dynamics and process-specific capacity curves require alternative adapters.')
group('distribution','Distribution and customer access','growth','5.7',[
 ('Reachable audience and channel budget','Deliver an offer to deduplicated eligible units','Qualified exposures and attributable spend'),
 ('Exposures, trial and fulfillment constraints','Acquire and deliver to a customer','Paid new customer and delivery cost'),
 ('Channel concentration and possible disruption','Replace a route or absorb loss of access','Recovered acquisition capacity and switching burden')],[
 ('qualified_contact_cost','currency/contact','Channel spending per distinct qualified contact'),
 ('acquisition_cost','currency/new paid customer','Nonduplicated acquisition spending per acquired customer'),
 ('channel_dependence','fraction/new customers/window','Share of acquisition depending on a specified route')],
 'Use cohort and channel identifiers; measure incremental acquisition where identifiable; exclude undelivered demand.',
 ['operating.acquisition_spend','operating.cost_per_lead','operating.conversion'],
 'Channel interaction, attribution, referral and replacement processes are not automatically inferred.')
group('capture','Value creation, collection and cash','growth and harvest','5.8',[
 ('Delivered outcome and customer alternative','Estimate incremental customer benefit net of adoption burden','Customer outcome vector'),
 ('Buyer, offer, price and transaction rules','Contract, bill and collect','Company cash receipts and receivables'),
 ('Receipts, delivery and operating obligations','Reconcile expenses, investment and working capital','Company liquidity and financing gap'),
 ('Available resources and obligations','Retain, reinvest or distribute under actual terms','Next-period resources or investor payment')],[
 ('customer_benefit','task-specific unit','Measured change against a named alternative; not revenue'),
 ('collected_receipts','currency/period','Cash actually received, distinct from booked revenue'),
 ('unit_contribution','currency/delivered unit','Receipt convention minus declared variable cost'),
 ('available_cash','currency/date','Unrestricted balance after identified obligations')],
 'Reconcile invoices, collection, costs and cash; avoid counting saved labor twice as both cost savings and output value.',
 ['operating.monthly_price','operating.variable_cost_per_customer','operating.fixed_cost','operating.monthly_working_capital_increase'],
 'Customer willingness to pay, deferred collection and alternative commercial models require new evidence/adapters.')
group('ecosystem','Competitive and dependency ecosystem','seed and growth','5.9',[
 ('Current alternatives and customer switching conditions','Compare the offer with real substitutes','Relative benefit and switching burden'),
 ('Supplier, platform and partner dependencies','Trace disruption and feasible replacement','Exposure, replacement cost and delay'),
 ('Transferable knowledge, interfaces and rights','Evaluate possible imitation under a stated effort','Conditional replication cost and differentiation lifetime')],[
 ('switching_burden','currency and hour/switch','Customer resources required to change alternatives'),
 ('input_dependence','fraction/critical input','Share reliant on a named supplier or platform'),
 ('replacement_time','day','Time to an acceptable alternative under a specific disruption')],
 'Trace shared dependencies across risks; use observed offers or scoped replication exercises instead of moat scores.',
 ['operating.monthly_price','operating.monthly_churn','operating.variable_cost_per_customer'],
 'Competitive dynamics and joint supplier shocks are supplied scenarios, not calibrated response models.')
group('environment','External operating conditions','growth','5.10',[
 ('Jurisdiction, infrastructure and social setting','Identify constraints on the chosen process','Applicable permissions, costs and access limits'),
 ('Macroeconomic or technical change','Specify affected mechanisms and event timing','Conditional input changes or process invalidation'),
 ('Constraint change and adaptation options','Choose a feasible response subject to resources','Adaptation cost, delay or closure condition')],[
 ('compliance_cost','currency/period or event','Obligations for a specified jurisdiction and activity'),
 ('infrastructure_availability','fraction/time window','Service meeting the defined availability criterion'),
 ('adaptation_delay','day/event','Time until the altered process meets constraints')],
 'Use applicable dated sources and joint stress scenarios; no universal country or industry multiplier.',
 ['operating.fixed_cost','operating.monthly_cash_tax','scenario.forced_failure_month'],
 'FX, legal interpretation and endogenous macro response are outside the executable adapter.')
group('stability','Stability, recovery and replication','growth','5.11',[
 ('Resource buffers and recurring obligations','Check continuing ability to operate','Survival margin and failure trigger'),
 ('Disruption and retained processes','Restore minimum viable operation','Recovery time and loss during interruption'),
 ('One functioning unit and expansion budget','Replicate roles, interfaces and capacity','New accepted capacity and ramp delay'),
 ('Higher load and repeated units','Compare marginal cost and quality at scale','Bottleneck or sustainable expansion boundary')],[
 ('runway','period','Cash/burn only under positive stationary net burn; otherwise use a schedule'),
 ('recovery_time','day/disruption','Time to a defined minimum operational capability'),
 ('replication_cost','currency/unit system','Cost of recreating accepted capacity with required support'),
 ('quality_at_load','task-specific unit/load','Acceptance performance at stated utilization')],
 'P4: repeat a unit with a new operator or location; record ramp costs, downtime and service quality under load.',
 ['terms.initial_company_cash','operating.capacity','operating.fixed_cost','operating.monthly_capex'],
 'Dynamic scaling, recovery policy and quality degradation curves remain proposed, not implemented.')
group('timing','Timing, latency and obsolescence','all layers','5.12',[
 ('Dated events and process prerequisites','Compose a feasible event schedule with dependencies','Delivery, funding and collection dates'),
 ('Process delays and changing alternatives','Compare benefit arrival with resource exhaustion and obsolescence','Liquidity gap and time-sensitive opportunity boundary')],[
 ('process_latency','day/transition','Elapsed time from specified input availability to accepted output'),
 ('funding_date','month/event','Date of available proceeds rather than a fundraising intention'),
 ('liquidity_date','month/event','Date cash is accessible to the investor, not a paper mark')],
 'Attach time to every record; distinguish observed duration from a forecast; test delayed funding before assuming rescue.',
 ['round.month','scenario.months','scenario.forced_failure_month','discount_rate_annual'],
 'Critical-path scheduling, adaptive policies and endogenous obsolescence are not implemented.')

routes=[('seed','production'),('seed','market'),('market','distribution'),('distribution','capture'),
 ('production','capture'),('founder','team'),('team','production'),('capital','production'),
 ('capital','distribution'),('capture','stability'),('stability','production'),('capture','capital'),
 ('ecosystem','market'),('ecosystem','production'),('environment','production'),('environment','market')]
links=[dict(source=a,target=b,kind='conditional_process_dependency',timing='same decision window or declared next period',
            empirical_status='hypothesis_requires_target_specific_evidence') for a,b in routes]
links += [dict(source='timing',target=g['id'],kind='temporal_annotation',empirical_status='definition_not_causal_effect') for g in groups if g['id']!='timing']

def main():
    vars=json.loads((ROOT/'registry/variables.json').read_text())
    ids={v['id'] for v in vars}
    assert len(groups)==12 and len({g['id'] for g in groups})==12
    assert all(set(g['adapter_bindings'])<=ids for g in groups)
    process_ids=[p['id'] for g in groups for p in g['processes']]
    assert len(process_ids)==len(set(process_ids))
    owner={g['id'] for g in groups}
    assert all(e['source'] in owner and e['target'] in owner for e in links)
    result=dict(version='0.3-theory-map',status='authored_conceptual_contracts_not_empirical_validation',
        source_sha256=hashlib.sha256((ROOT/'startup-investment-framework-v0.1.md').read_bytes()).hexdigest(),
        layer_outputs={'seed':'incremental outcome vector under a reference task and configuration',
          'growth':'feasible delivery, survival, recovery and replication under resource constraints',
          'harvest':'investor-specific receipts, remaining claims and dated exposure'},
        groups=groups,links=links,
        binding_semantics='Candidate evidence-to-parameter routes; not automatic mappings or causal estimates.',
        stopping_rule='An operational leaf or explicitly missing measurement with a next action; depth follows purpose.',
        exclusions=['no composite score','no forecast probability from reputation','no empirical validation implied by structural coverage'])
    (ROOT/'registry/theory_processes.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    lines=['# Theory decomposition and implementation boundary','',
        'The original theory is the parent framework. The financial engine is one scoped child; Discovery Loop is one public-evidence application.','',
        '**Status:** authored conceptual decomposition across all twelve original groups. This does not mean every branch is executable or empirically established.','',
        '## Three different outputs','',
        '- Seed: incremental usefulness of components and their arrangement, relative to a task and baseline.',
        '- Growth: feasible production, adoption, survival, recovery and replication under constraints.',
        '- Harvest: what this investor contributes, can receive, may lose, and must wait for under actual rights.','',
        '## Metaphor, mapping and recursion','',
        'Ask how the planting system works; map candidate relationships back to the startup; identify the limit of correspondence; formulate a target-domain hypothesis; design a measurement. A planting analogy generates questions, not proof. Repeat the input/process/output/evidence contract at the required depth.','',
        'Constants are invariant only relative to a declared comparison. Product components and their arrangement are separate interventions. Demand awareness, trial, payment and retention require separate observation; they are not an inevitable funnel.','',
        'Q1/Q2/Q3 describe direct measurement, indirect inference and future-dependent estimation. D0/D1/D2 describe available observations, obtainable missing observations and currently unobservable outcomes. A stored forecast does not turn its future target into an observation.','']
    for g in groups:
        lines += [f'## {g["name"]}', '',f'Original anchor: sections {g["original_section"]}. Layer: {g["layer"]}.','',
            '| Input | Process | Output |','|---|---|---|']
        lines += [f'| {p["input"]} | {p["transformation"]} | {p["output"]} |' for p in g['processes']]
        lines += ['', '| Measurement leaf | Unit | Operational definition |','|---|---|---|']
        lines += [f'| {x["name"]} | {x["unit"]} | {x["definition"]} |' for x in g['measurement_leaves']]
        lines += ['', '**Measurement plan:** '+g['measurement_plan'],'',
            '**Potential adapter route:** '+', '.join('`'+x+'`' for x in g['adapter_bindings'])+'.',
            '', '**Open boundary:** '+g['unimplemented_or_unidentified'],'']
    lines += ['## Connections and retained uncertainty','',
        'Containment, temporal ordering, resource transfers, contracts, measurements and causal hypotheses are different relation types. Time-index feedback: resources at t affect production and receipts at t, which affect resources at t+1. Correlated risks must not be multiplied as independent probabilities.','',
        'The process registry records candidate cross-group dependencies separately from group membership. Parameter bindings are proposed interpretation routes, never automatic numerical inference. A founder task result cannot directly become a churn estimate without a justified relationship.','',
        '## Acceptance boundary','',
        f'This map contains {len(groups)} groups, {len(process_ids)} process sketches and {sum(len(g["measurement_leaves"]) for g in groups)} illustrative measurement leaves. They are distinct from the existing 37 executable numeric inputs. Counts establish structure only. Each branch can be opened further when its measurement or mechanism is inadequate. These sketches do not instantiate every operational contract field; see [the source audit](audit/COMPLETENESS_REVIEW.md) and [operational protocol](audit/OPERATIONAL_SPEC.md).','',
        'See [the full theory-first paper](paper/paper.md), [financial formulas](FORMULAS.md), [data contract](DATA_CONTRACT.md), and [original concept](startup-investment-framework-v0.1.md).','']
    (ROOT/'THEORY.md').write_text('\n'.join(lines),encoding='utf8')
    print(json.dumps({'groups':len(groups),'process_sketches':len(process_ids),'illustrative_measurement_leaves':sum(len(g['measurement_leaves']) for g in groups),'empirical_validation':False}))

if __name__=='__main__':main()
