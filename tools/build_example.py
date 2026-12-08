"""Author a reproducible SYNTHETIC case. No empirical probabilities are implied."""
from pathlib import Path
from copy import deepcopy
import json

ROOT=Path(__file__).resolve().parents[1]
terms={'initial_investment':200000,'initial_pre_money':800000,'initial_company_raise':200000,
       'initial_company_cash':0,'upfront_investor_fee':5000,'monthly_investor_admin_cash':300,
       'monthly_investor_hours':8,'hourly_shadow_value':50,'security':'common','preference_multiple':0}
op={'initial_customers':50,'eligible_prospects':50000,'acquisition_spend':5000,
    'cost_per_lead':20,'conversion':0.08,'monthly_churn':0.03,'capacity':2000,
    'monthly_price':100,'variable_cost_per_customer':25,'fixed_cost':12000,
    'monthly_capex':500,'monthly_cash_tax':0,'monthly_working_capital_increase':0}
base={'id':'base_sale','currency':'USD','probability':0.35,
    'probability_basis':'Illustrative author-chosen weight, NOT estimated from startup data.',
    'assumptions':['SYNTHETIC: not a real company.', 'Stationary monthly response parameters.',
                   'Full-month billing and same-month collection.', 'One common-equity round is available at month 12.',
                   'Exit buyer at month 60 and revenue multiple are hypothetical.', 'Tax inputs are explicit zeros for illustration, not a legal conclusion.'],
    'months':60,'operating':op,
    'rounds':[{'month':12,'pre_money':1500000,'company_raise':500000,'investor_subscription':50000,'security':'common'}],
    'forced_failure_month':None,'exit_mode':'sale','exit_revenue_multiple':4,
    'failure_asset_value':20000,'debt_at_exit':0,'exit_transaction_cost':10000,'investor_exit_tax':0}
down=deepcopy(base);down.update(id='weak_demand_no_follow_on',probability=0.35,rounds=[],exit_revenue_multiple=1)
down['operating'].update(conversion=0.025,monthly_churn=0.08)
down['assumptions']=['SYNTHETIC weak-demand state; no later financing is available; stop when cash cannot meet obligations.']
up=deepcopy(base);up.update(id='strong_sale',probability=0.20,exit_revenue_multiple=5)
up['operating'].update(acquisition_spend=8000,cost_per_lead=15,conversion=0.18,monthly_churn=0.02,
                       monthly_price=120,capacity=4000,fixed_cost=16000)
up['assumptions']=['SYNTHETIC strong-demand state; high conversion and favorable exit are joint assumptions, not independent probabilities.']
locked=deepcopy(base);locked.update(id='operating_but_no_exit',probability=0.10,exit_mode='no_exit')
locked['assumptions']=['SYNTHETIC: base operations continue, but no sale or dividend occurs within 60 months. The terminal mark is not accessible cash.']
case={'version':'0.2','currency':'USD','period_unit':'month','evidence_status':'SYNTHETIC_UNCALIBRATED',
      'discount_rate_annual':0.15,'discount_rate_basis':'Illustrative annual hurdle; not estimated cost of capital.',
      'loss_budget':150000,'tail_mass':0.05,'terms':terms,'scenarios':[down,base,up,locked]}
(ROOT/'examples').mkdir(exist_ok=True)
(ROOT/'examples/synthetic_case.json').write_text(json.dumps(case,indent=2)+'\n',encoding='utf8')
print('Wrote explicitly synthetic four-scenario case.')
