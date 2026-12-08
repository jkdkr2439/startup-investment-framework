"""Conditional investment exposure model. No learned probabilities or recommendations.

All cash uses one declared nominal currency. Time is integer months, rates annual
unless their field says monthly. See FORMULAS.md for scope and timing contracts.
"""
from __future__ import annotations
import math


class ModelError(ValueError):
    pass


def number(value, name, low=0, high=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ModelError(f'{name}: finite numeric input required; missing is not zero')
    if value < low or (high is not None and value > high):
        raise ModelError(f'{name}: outside permitted range')
    return float(value)


def integer(value, name, low=0, high=None):
    result = number(value, name, low, high)
    if not result.is_integer():
        raise ModelError(f'{name}: integer required')
    return int(result)


def fields(data, required, label):
    if not isinstance(data, dict):
        raise ModelError(f'{label}: object required')
    if set(data) != set(required):
        raise ModelError(f'{label}: missing={set(required)-set(data)}, unknown={set(data)-set(required)}')


def ratio(a, b):
    return None if b == 0 else a / b


def npv(flows, annual_rate):
    r = number(annual_rate, 'annual_rate')
    total = 0.0
    for month, amount in flows:
        integer(month, 'month')
        number(amount, 'cash flow', low=-float('inf'))
        total += amount / (1 + r) ** (month / 12)
    return total


def annual_irr(flows):
    """Only a conventional cash sequence is eligible; no arbitrary root selection."""
    by_month = {}
    for month, amount in flows:
        integer(month, 'IRR month')
        number(amount, 'IRR amount', low=-float('inf'))
        by_month[month] = by_month.get(month, 0) + amount
    items = [(m, a) for m, a in sorted(by_month.items()) if abs(a) > 1e-10]
    signs = [1 if a > 0 else -1 for _, a in items]
    changes = sum(a != b for a, b in zip(signs, signs[1:]))
    if not signs or changes == 0:
        return {'value': None, 'status': 'no_sign_change'}
    if changes != 1 or signs[0] != -1:
        return {'value': None, 'status': 'nonconventional_not_solved'}
    # Solve log(1+r), avoiding roots below -100% and preserving year units.
    def value(x):
        exponents=[-x*(m-items[0][0])/12 for m,_ in items]
        scale=max(exponents)
        return sum(a*math.exp(e-scale) for (_,a),e in zip(items,exponents))
    lo, hi = -20.0, 20.0
    try:
        if value(lo) < 0 or value(hi) > 0:
            return {'value': None, 'status': 'outside_solver_bracket'}
        for _ in range(150):
            mid = (lo+hi)/2
            if value(mid) > 0:
                lo = mid
            else:
                hi = mid
    except OverflowError:
        return {'value': None, 'status': 'outside_numeric_range'}
    return {'value': math.expm1((lo+hi)/2), 'status': 'unique_conventional_root'}


def diluted_ownership(old_fraction, pre_money, raised, investor_subscription):
    a = number(old_fraction, 'ownership', 0, 1)
    v = number(pre_money, 'pre_money')
    k = number(raised, 'raised')
    j = number(investor_subscription, 'investor_subscription', 0, k)
    if v+k <= 0:
        raise ModelError('Positive post-money value required')
    return (a*v+j)/(v+k)


def waterfall(equity_cash, ownership, security, preference_basis, multiple):
    """One holder's preference over otherwise common equity; no competing classes."""
    e = number(equity_cash, 'equity_cash')
    a = number(ownership, 'ownership', 0, 1)
    basis = number(preference_basis, 'preference_basis')
    mult = number(multiple, 'preference_multiple')
    if security == 'common':
        payout = a*e
    elif security == 'single_nonparticipating_preferred':
        payout = max(min(e, basis*mult), a*e)
    elif security == 'single_uncapped_participating_preferred':
        first = min(e, basis*mult)
        payout = first+a*(e-first)
    else:
        raise ModelError('Unsupported security; no silent simplification')
    if a == 0 and basis > 0 and security != 'common':
        raise ModelError('Preference with zero ownership is outside this model')
    return {'investor': payout, 'other_equity': e-payout}


def validate_measurement(record, unit, frame, currency=None):
    """Evidence gateway; a hypothesis never becomes an observation by arithmetic."""
    required = ('value','unit','frame','currency','measurement_type','data_state',
                'status','source','as_of','definition')
    fields(record, required, 'measurement')
    if record['unit'] != unit or record['frame'] != frame or record['currency'] != currency:
        raise ModelError('Measurement unit/frame/currency mismatch')
    if record['measurement_type'] not in ('Q1','Q2','Q3') or record['data_state'] not in ('D0','D1','D2'):
        raise ModelError('Unknown measurement/data-state code')
    if record['status'] not in ('observed','assumed','forecast','missing','not_applicable'):
        raise ModelError('Unknown evidence status')
    if record['status'] in ('missing','not_applicable'):
        if record['value'] is not None:
            raise ModelError('Missing/not-applicable value must be null')
        raise ModelError('No numeric evidence available')
    if record['status']=='observed' and (record['data_state']!='D0' or not record['source'] or not record['as_of']):
        raise ModelError('Observed record requires D0, source and observation time')
    if not record['definition']:
        raise ModelError('Operational definition required')
    return number(record['value'], 'measurement value', low=-float('inf'))


OPERATING_FIELDS = ('initial_customers','eligible_prospects','acquisition_spend',
    'cost_per_lead','conversion','monthly_churn','capacity','monthly_price',
    'variable_cost_per_customer','fixed_cost','monthly_capex','monthly_cash_tax',
    'monthly_working_capital_increase')
TERM_FIELDS = ('initial_investment','initial_pre_money','initial_company_raise',
    'initial_company_cash','upfront_investor_fee','monthly_investor_admin_cash',
    'monthly_investor_hours','hourly_shadow_value','security','preference_multiple')
SCENARIO_FIELDS = ('id','currency','probability','probability_basis','assumptions',
    'months','operating','rounds','forced_failure_month','exit_mode','exit_revenue_multiple',
    'failure_asset_value','debt_at_exit','exit_transaction_cost','investor_exit_tax')


def simulate(terms, scenario, currency, annual_discount_rate):
    fields(terms, TERM_FIELDS, 'terms')
    fields(scenario, SCENARIO_FIELDS, 'scenario')
    fields(scenario['operating'], OPERATING_FIELDS, 'operating')
    if scenario['currency'] != currency:
        raise ModelError('Currency mismatch; FX adapter required')
    horizon = integer(scenario['months'], 'months', 1, 1200)
    if not scenario['id'] or not isinstance(scenario['assumptions'], list):
        raise ModelError('Scenario identity and assumption list required')
    if scenario['probability'] is not None:
        number(scenario['probability'], 'probability', 0, 1)
        if not scenario['probability_basis']:
            raise ModelError('Probability basis required')
    op = {k:number(v, k, 0, 1 if k in ('conversion','monthly_churn') else None)
          for k,v in scenario['operating'].items()}
    if op['cost_per_lead'] <= 0:
        raise ModelError('cost_per_lead must be positive')
    if op['initial_customers'] > op['capacity']:
        raise ModelError('Initial customers exceed capacity')
    for k in TERM_FIELDS:
        if k not in ('security','hourly_shadow_value'):
            number(terms[k], k)
    shadow = terms['hourly_shadow_value']
    if shadow is not None:
        number(shadow, 'hourly_shadow_value')
    if terms['initial_investment'] <= 0:
        raise ModelError('Initial investment must be positive')
    initial = terms['initial_investment']
    ownership = diluted_ownership(0, terms['initial_pre_money'], terms['initial_company_raise'], initial)
    # This intentionally rejects unsupported multi-class legal economics.
    waterfall(0, ownership, terms['security'], initial, terms['preference_multiple'])
    if terms['security'] != 'common' and scenario['rounds']:
        raise ModelError('Preferred securities with later rounds need a multi-class adapter')
    rounds = {}
    for event in scenario['rounds']:
        fields(event, ('month','pre_money','company_raise','investor_subscription','security'), 'round')
        month = integer(event['month'], 'round month', 1, horizon)
        if month in rounds or event['security'] != 'common':
            raise ModelError('One common-equity round per month is supported')
        diluted_ownership(ownership,event['pre_money'],event['company_raise'],event['investor_subscription'])
        rounds[month] = event
    failure_month = scenario['forced_failure_month']
    if failure_month is not None:
        integer(failure_month, 'forced_failure_month', 1, horizon)
    if scenario['exit_mode'] not in ('sale','no_exit'):
        raise ModelError('Explicit sale or no_exit mode required')
    for k in ('exit_revenue_multiple','failure_asset_value','debt_at_exit','exit_transaction_cost','investor_exit_tax'):
        number(scenario[k], k)
    cash = terms['initial_company_cash']+terms['initial_company_raise']
    customers = op['initial_customers']
    remaining = op['eligible_prospects']
    invested = initial
    flows = [(0, -initial-terms['upfront_investor_fee'])]
    outflows = initial+terms['upfront_investor_fee']
    trace = []
    failed = False
    unpaid = 0.0
    for month in range(1,horizon+1):
        start = cash
        event = rounds.get(month)
        company_raise = investor_call = 0.0
        if event:
            company_raise = event['company_raise'];investor_call=event['investor_subscription']
            ownership = diluted_ownership(ownership,event['pre_money'],company_raise,investor_call)
            invested += investor_call
        investor_cost = investor_call+terms['monthly_investor_admin_cash']
        outflows += investor_cost
        flows.append((month,-investor_cost))
        retained = customers*(1-op['monthly_churn'])
        leads = min(remaining,op['acquisition_spend']/op['cost_per_lead'])
        remaining -= leads
        demand = leads*op['conversion']
        new = min(demand,max(0,op['capacity']-retained))
        customers = retained+new
        revenue = customers*op['monthly_price']
        variable = customers*op['variable_cost_per_customer']
        operating_cost = variable+op['fixed_cost']+op['acquisition_spend']
        other_cost = op['monthly_capex']+op['monthly_cash_tax']+op['monthly_working_capital_increase']
        requested_end = start+company_raise+revenue-operating_cost-other_cost
        unpaid = max(0,-requested_end)
        cash = max(0,requested_end)
        failed = unpaid > 1e-8 or month == failure_month
        trace.append({'month':month,'opening_cash':start,'company_raise':company_raise,
            'investor_subscription':investor_call,'ownership':ownership,'leads':leads,
            'new_customers':new,'customers':customers,'revenue':revenue,
            'operating_cost':operating_cost,'other_cash_cost':other_cost,
            'contribution_before_acquisition':revenue-variable,
            'acquisition_cost_per_new_customer':ratio(op['acquisition_spend'],new),
            'cash_if_all_obligations_paid':requested_end,'unpaid_obligations':unpaid,
            'closing_cash':cash,'failed':failed})
        if failed:
            break
    month = trace[-1]['month']
    liquidated = failed or scenario['exit_mode']=='sale'
    enterprise = scenario['failure_asset_value'] if failed else 12*trace[-1]['revenue']*scenario['exit_revenue_multiple']
    equity_cash = max(0,enterprise+cash-scenario['debt_at_exit']-unpaid-scenario['exit_transaction_cost'])
    allocation = waterfall(equity_cash,ownership,terms['security'],initial,terms['preference_multiple'])
    gross_claim = allocation['investor']
    tax = scenario['investor_exit_tax'] if liquidated else 0.0
    # Separate tax is a cash payment, potentially exceeding proceeds in this abstraction.
    receipts = gross_claim if liquidated else 0.0
    flows.extend([(month,receipts),(month,-tax)])
    outflows += tax
    residual = 0.0 if liquidated else gross_claim
    cash_npv = npv(flows,annual_discount_rate)
    hours = month*terms['monthly_investor_hours']
    shadow_npv = None if shadow is None and hours>0 else npv(
        [(m,terms['monthly_investor_hours']*(shadow or 0)) for m in range(1,month+1)],annual_discount_rate)
    # For unrealized cases the mark is reported separately; it is never a receipt.
    mark_npv = cash_npv+residual/(1+annual_discount_rate)**(month/12)
    monthly = {}
    for t,amount in flows:monthly[t]=monthly.get(t,0)+amount
    cumulative=0.0;capital_at_risk=0.0;balances=[]
    for t,amount in sorted(monthly.items()):
        cumulative+=amount;capital_at_risk=max(capital_at_risk,-cumulative);balances.append((t,cumulative))
    payback=next((t for i,(t,b) in enumerate(balances) if b>=-1e-8 and all(v>=-1e-8 for _,v in balances[i:])),None)
    return {'id':scenario['id'],'currency':currency,'probability':scenario['probability'],
        'probability_basis':scenario['probability_basis'],'status':'liquidated_failure' if failed else ('sold' if liquidated else 'unrealized_at_horizon'),
        'end_month':month,'invested_principal':invested,'cash_outflows':outflows,
        'cash_receipts':receipts,'cash_net_to_horizon':receipts-outflows,
        'terminal_cash_profit':receipts-outflows if liquidated else None,
        'cash_roi_to_horizon':(receipts-outflows)/outflows,
        'gross_principal_moic_to_horizon':receipts/invested,
        'terminal_cash_irr':annual_irr(flows) if liquidated else {'value':None,'status':'unrealized'},
        'cash_only_npv':cash_npv,'mark_inclusive_npv':mark_npv,
        'economic_npv_including_time':None if shadow_npv is None else mark_npv-shadow_npv,
        'shadow_time_cost_pv':shadow_npv,'investor_hours':hours,'unrealized_equity_mark':residual,
        'peak_net_cash_committed':capital_at_risk,'sustained_cash_payback_month':payback,
        'final_ownership':ownership,'terminal_enterprise_value':enterprise,'terminal_company_cash':cash,
        'unpaid_operating_obligations':unpaid,'equity_pool':equity_cash,'equity_allocation':allocation,
        'operating_break_even_customers':(op['fixed_cost']+op['acquisition_spend'])/(op['monthly_price']-op['variable_cost_per_customer']) if op['monthly_price']>op['variable_cost_per_customer'] else None,
        'assumptions':scenario['assumptions'],'cash_flows':[{'month':t,'amount':a} for t,a in flows],'trace':trace}


def tail_mean_loss(loss_probability_pairs, tail_mass):
    number(tail_mass,'tail_mass',0,1)
    if tail_mass<=0:raise ModelError('Positive tail mass required')
    if not math.isclose(sum(p for _,p in loss_probability_pairs),1,abs_tol=1e-9):
        raise ModelError('Probabilities must sum to one')
    remaining=tail_mass;total=0.0
    for loss,p in sorted(loss_probability_pairs,reverse=True):
        number(loss,'loss');number(p,'probability',0,1)
        mass=min(remaining,p);total+=loss*mass;remaining-=mass
        if remaining<=1e-12:break
    return total/tail_mass


def evaluate(case):
    fields(case,('version','currency','period_unit','evidence_status','discount_rate_annual',
        'discount_rate_basis','loss_budget','tail_mass','terms','scenarios'),'case')
    if case['version']!='0.2' or case['period_unit']!='month':
        raise ModelError('Version 0.2 and monthly periods required')
    if not re_currency(case['currency']) or not case['evidence_status'] or not case['discount_rate_basis']:
        raise ModelError('Currency and assumption provenance required')
    rate=number(case['discount_rate_annual'],'discount_rate_annual')
    budget=number(case['loss_budget'],'loss_budget')
    tail=number(case['tail_mass'],'tail_mass',0,1)
    if tail<=0 or not case['scenarios']:raise ModelError('Positive tail mass and scenarios required')
    rows=[simulate(case['terms'],s,case['currency'],rate) for s in case['scenarios']]
    if len({r['id'] for r in rows})!=len(rows):raise ModelError('Duplicate scenario ID')
    probabilities=[r['probability'] for r in rows]
    weighted=None
    if all(p is not None for p in probabilities):
        if not math.isclose(sum(probabilities),1,abs_tol=1e-9):raise ModelError('Probabilities must sum to one; no implicit normalization')
        mean=lambda key:sum(r['probability']*r[key] for r in rows)
        known_loss=sum(r['probability'] for r in rows if r['terminal_cash_profit'] is not None and r['terminal_cash_profit'] < -1e-8)
        unresolved=sum(r['probability'] for r in rows if r['terminal_cash_profit'] is None)
        losses=[(max(0,-r['cash_net_to_horizon']),r['probability']) for r in rows]
        weighted={'expected_cash_outflows':mean('cash_outflows'),'expected_cash_receipts':mean('cash_receipts'),
            'expected_cash_net_to_horizon':mean('cash_net_to_horizon'),'expected_cash_only_npv':mean('cash_only_npv'),
            'expected_mark_inclusive_npv':mean('mark_inclusive_npv'),
            'expected_cash_roi_to_horizon':mean('cash_roi_to_horizon'),
            'ratio_of_expected_receipts_to_expected_principal':ratio(mean('cash_receipts'),mean('invested_principal')),
            'probability_cash_not_recovered_by_horizon':sum(p for loss,p in losses if loss>1e-8),
            'probability_unrecovered_cash_exceeds_budget':sum(p for loss,p in losses if loss>budget),
            'terminal_loss_probability_bounds':[known_loss,known_loss+unresolved],
            'probability_unrealized':unresolved,'worst_tail_mean_unrecovered_cash':tail_mean_loss(losses,tail),
            'tail_mass':tail,'interpretation':'Conditional on supplied exhaustive, mutually exclusive scenario probabilities; not calibrated failure rates.'}
    return {'version':'0.2','currency':case['currency'],'evidence_status':case['evidence_status'],
        'weighted':weighted,'probability_status':'complete_supplied_weights' if weighted else 'incomplete_weights_no_probability_claim',
        'envelope':{k:[min(r[k] for r in rows),max(r[k] for r in rows)] for k in ('cash_net_to_horizon','cash_only_npv','mark_inclusive_npv','peak_net_cash_committed')},
        'scenarios':rows}


def re_currency(value):
    return isinstance(value,str) and len(value)==3 and value.isalpha() and value.isupper()


def required_equity_for_break_even(investment, ownership, years, annual_rate):
    number(investment,'investment');number(ownership,'ownership',0,1)
    number(years,'years');number(annual_rate,'annual_rate')
    if ownership==0:raise ModelError('Zero ownership has no finite equity threshold')
    return investment*(1+annual_rate)**years/ownership


def two_state_probability_boundary(investment, success_receipt, failure_receipt, years, annual_rate):
    for name,value in locals().copy().items():number(value,name)
    if success_receipt<=failure_receipt:raise ModelError('Distinct ordered receipts required')
    # A value outside [0,1] is retained, not disguised as a probability estimate.
    return (investment*(1+annual_rate)**years-failure_receipt)/(success_receipt-failure_receipt)
