"""Export scoped system identities, computational leaves and OPEN evidence tasks."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'registry';OUT.mkdir(exist_ok=True)

systems=[
 ('investment','portfolio','Investor exposure relationship','Resource commitments and contracts','Dated receipts, claims, losses and liquidity'),
 ('investor','investment','Investor resource system','Cash, hours and obligations','Contributions and resource depletion'),
 ('startup','investment','Startup operating system','Capital, people, product and market conditions','Customer outcomes and company cash'),
 ('acquisition','startup','Acquisition system','Budget, contacts and product offer','New paid customers'),
 ('continuity','startup','Customer continuity','Prior customers and service conditions','Retained customers'),
 ('delivery','startup','Delivery system','Demand and operational capacity','Billable fulfilled service'),
 ('liquidity','startup','Company liquidity','Receipts, costs and financing','Closing cash and financing gaps'),
 ('ownership','investment','Ownership transformation','Existing fraction and issuance terms','Updated fraction and subscription obligation'),
 ('exit','investment','Exit and distribution','Operating asset value, cash and claims','Investor receipt or unrealized mark'),
 ('risk','investment','Conditional exposure aggregation','Scenario paths and probability evidence','Ranges, conditional statistics and unresolved mass'),
 ('evidence','investment','Evidence revision process','Observations, definitions and assumptions','Versioned bindings and measurement gaps')]
records=[]
for sid,parent,name,inp,out in systems:
 records.append({'id':sid,'parent':parent,'name':name,'frame':'one investor / one startup / monthly / one currency',
    'input':inp,'output':out,'goal':'Explain exposure without fabricating unobserved quantities.',
    'invariants':['traceability','typed quantities','missing is not zero'],
    'open':'Empirical validity of supplied mechanism parameters and applicability to the target company.',
    'status':'computational_adapter' if sid!='evidence' else 'explicit_workflow_not_autonomous_learning'})
edges=[('investor','liquidity'),('liquidity','acquisition'),('acquisition','delivery'),
       ('continuity','delivery'),('delivery','liquidity'),('liquidity','exit'),
       ('investor','ownership'),('ownership','exit'),('exit','risk'),('risk','evidence'),('evidence','investor')]
(OUT/'systems.json').write_text(json.dumps({'external_parent':'portfolio','nodes':records,
    'flows':[{'from':a,'to':b,'type':'OUTPUT_TO_INPUT','time':'same month or explicitly next revision; see SYSTEM_MAP.md'} for a,b in edges]},indent=2)+'\n',encoding='utf8')

specs=[
 ('terms.initial_investment','investor','currency','Subscribed principal at month 0','subscription contract and bank payment'),
 ('terms.initial_pre_money','ownership','currency','Pre-money fully diluted equity value','priced round term sheet and cap table'),
 ('terms.initial_company_raise','liquidity','currency','All primary equity cash received at month 0','round closing statement'),
 ('terms.initial_company_cash','liquidity','currency','Cash before this primary round','opening bank balance'),
 ('terms.upfront_investor_fee','investor','currency','External investor fee at month 0, outside company raise','fee invoice'),
 ('terms.monthly_investor_admin_cash','investor','currency/month','Investor administration spending, not funding to company','expense schedule'),
 ('terms.monthly_investor_hours','investor','hour/month','Unpaid investor time devoted to the deal','time log or declared resource budget'),
 ('terms.hourly_shadow_value','investor','currency/hour','Explicit value of best foregone use of those hours; may be unknown','alternative use and valuation basis'),
 ('terms.preference_multiple','exit','dimensionless','Multiple of initial principal for the supported sole preferred claim','contract; not applicable to common'),
 ('operating.initial_customers','continuity','customer','Billable customer count entering month 1','billing ledger'),
 ('operating.eligible_prospects','acquisition','prospect','Distinct uncontacted reachable prospects, excluding initial customers','segment sampling and reachability definition'),
 ('operating.acquisition_spend','acquisition','currency/month','Monthly channel spending, paid even if capacity or prospects bind','attributed channel cost'),
 ('operating.cost_per_lead','acquisition','currency/contact','Cost per distinct qualified contacted prospect','channel cost and qualified-contact denominator'),
 ('operating.conversion','acquisition','customer/contact','Fraction of contacted prospects willing to become paying customers before capacity constraint','qualified cohort conversion test'),
 ('operating.monthly_churn','continuity','fraction/month','Fraction of previous active customers lost at month start','customer cohort history'),
 ('operating.capacity','delivery','customer','Maximum simultaneously billable customers','capacity and service-quality test'),
 ('operating.monthly_price','delivery','currency/customer/month','Collected monthly revenue per active customer','invoice and collection data'),
 ('operating.variable_cost_per_customer','delivery','currency/customer/month','Variable cash delivery cost per active customer','unit cost ledger'),
 ('operating.fixed_cost','liquidity','currency/month','Fixed operating cash cost excluding acquisition','payroll and operating ledger'),
 ('operating.monthly_capex','liquidity','currency/month','Capital expenditure cash paid','asset purchase schedule'),
 ('operating.monthly_cash_tax','liquidity','currency/month','Company cash tax, explicitly supplied','applicable tax computation or scenario input'),
 ('operating.monthly_working_capital_increase','liquidity','currency/month','Net operating cash tied up in working capital; this adapter accepts nonnegative increases','receivables/payables/inventory schedule'),
 ('round.month','ownership','month','Financing before this month\'s operations','closing schedule'),
 ('round.pre_money','ownership','currency','Fully diluted pre-money value at this later round','round terms'),
 ('round.company_raise','liquidity','currency','Total common-equity primary issuance cash','round terms'),
 ('round.investor_subscription','investor','currency','This investor\'s portion of later primary money','commitment schedule'),
 ('scenario.months','investment','month','Scenario horizon or sale month','explicit investor horizon assumption'),
 ('scenario.forced_failure_month','liquidity','month','Optional externally imposed end-of-month closure shock','scenario hypothesis, not a probability estimate'),
 ('scenario.exit_revenue_multiple','exit','dimensionless','Enterprise value / annualized final-month revenue','matched comparable/offer or explicitly hypothetical multiple'),
 ('scenario.failure_asset_value','exit','currency','Realizable operating assets at closure, excluding cash and debt','asset recovery evidence'),
 ('scenario.debt_at_exit','exit','currency','Outstanding senior debt; principal and accrued amounts explicitly included','conditional debt schedule'),
 ('scenario.exit_transaction_cost','exit','currency','Company-level transaction or closure cash costs ahead of equity','fee and closure estimate'),
 ('scenario.investor_exit_tax','investor','currency','Investor cash tax paid upon the actual liquidity event','jurisdiction-specific computation supplied externally'),
 ('scenario.probability','risk','probability','Probability of this complete joint scenario; null permitted','explicit empirical estimate or marked subjective assumption'),
 ('discount_rate_annual','investor','fraction/year','Effective annual nominal hurdle/discount rate','opportunity/risk convention rationale'),
 ('loss_budget','investor','currency','User-defined unrecovered-cash threshold','investor constraints'),
 ('tail_mass','risk','probability','Mass of worst unrecovered-cash outcomes to average','declared risk reporting convention')]
variables=[]
for key,owner,unit,definition,source in specs:
 variables.append({'id':key,'system':owner,'definition':definition,'unit':unit,
     'time_basis':'month unless explicitly year or event','source_needed':source,
     'missing_policy':'null stays unknown; required computation rejects missing input',
     'measurement_class':'depends on evidence: Q1 direct, Q2 proxy, Q3 forecast',
     'data_state':'D0 observed / D1 obtainable / D2 future-unobservable',
     'demo_evidence':'SYNTHETIC_ASSUMPTION_ONLY'})
(OUT/'variables.json').write_text(json.dumps(variables,indent=2)+'\n',encoding='utf8')
formulas=[
 ('F01','contact_acquisition',['operating.acquisition_spend','operating.cost_per_lead','operating.eligible_prospects'],'src/investment_model.py:simulate','behavioral_adapter'),
 ('F02','retention_and_capacity',['operating.initial_customers','operating.monthly_churn','operating.conversion','operating.capacity'],'src/investment_model.py:simulate','behavioral_adapter'),
 ('F03','company_cash',['operating.monthly_price','operating.variable_cost_per_customer','operating.fixed_cost','operating.monthly_capex','operating.monthly_cash_tax','operating.monthly_working_capital_increase'],'src/investment_model.py:simulate','accounting_identity_given_timing'),
 ('F04','ownership',['terms.initial_pre_money','terms.initial_company_raise','terms.initial_investment','round.pre_money','round.company_raise','round.investor_subscription'],'src/investment_model.py:diluted_ownership','scoped_contract_arithmetic'),
 ('F05','terminal_pool',['scenario.exit_revenue_multiple','scenario.failure_asset_value','scenario.debt_at_exit','scenario.exit_transaction_cost'],'src/investment_model.py:simulate','valuation_hypothesis_then_accounting'),
 ('F06','waterfall',['terms.preference_multiple','terms.initial_investment'],'src/investment_model.py:waterfall','scoped_contract_arithmetic'),
 ('F07','discounting',['discount_rate_annual','scenario.months'],'src/investment_model.py:npv','mathematical_identity_given_convention'),
 ('F08','risk_summary',['scenario.probability','loss_budget','tail_mass'],'src/investment_model.py:evaluate','conditional_statistics_not_calibration')]
(OUT/'formulas.json').write_text(json.dumps([{'id':fid,'name':name,'input_leaf_ids':inputs,'implementation':impl,'evidence_kind':kind,'scope':'See FORMULAS.md; intermediate derived inputs are retained in monthly traces.'} for fid,name,inputs,impl,kind in formulas],indent=2)+'\n',encoding='utf8')
template={'value':None,'unit':'fraction/month','frame':'customer_cohort','currency':None,
    'measurement_type':'Q1','data_state':'D1','status':'missing','source':None,'as_of':None,
    'definition':'Fraction of prior active paid customers leaving during a defined monthly window.'}
(OUT/'measurement_template.json').write_text(json.dumps(template,indent=2)+'\n',encoding='utf8')
ids={v['id'] for v in variables}
assert all(set(f[2])<=ids for f in formulas)
print(json.dumps({'systems':len(records),'computational_leaves':len(variables),'formula_groups':len(formulas)}))
