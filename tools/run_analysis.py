"""Run a supplied case and bounded sensitivities; writes reproducible local artifacts."""
from pathlib import Path
from copy import deepcopy
import argparse, hashlib, json, sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from investment_model import ModelError, evaluate, simulate, required_equity_for_break_even, two_state_probability_boundary

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('case',nargs='?',default=str(ROOT/'examples/synthetic_case.json'))
    parser.add_argument('--output',default=str(ROOT/'results'))
    args=parser.parse_args()
    source=Path(args.case);case=json.loads(source.read_text(encoding='utf8'))
    result=evaluate(case)
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    result['provenance']={'input_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'engine_sha256':hashlib.sha256((ROOT/'src/investment_model.py').read_bytes()).hexdigest(),
        'source_file':source.name,'inference_calls':0,'random_sampling':False}
    (out/'scenario_results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf8')
    base=next((s for s in case['scenarios'] if s['id']=='base_sale'),case['scenarios'][0])
    base_result=simulate(case['terms'],base,case['currency'],case['discount_rate_annual'])
    sensitivities=[]
    for field in ('conversion','monthly_churn','monthly_price','cost_per_lead','fixed_cost'):
        for factor in (0.8,1.2):
            modified=deepcopy(base);modified['operating'][field]*=factor
            try:
                r=simulate(case['terms'],modified,case['currency'],case['discount_rate_annual'])
            except ModelError as exc:
                sensitivities.append({'field':field,'factor':factor,'value':modified['operating'][field],
                    'status':'outside_adapter_domain','reason':str(exc),'delta_cash_only_npv':None})
                continue
            sensitivities.append({'field':field,'factor':factor,'value':modified['operating'][field],
                'status':r['status'],'end_month':r['end_month'],'cash_only_npv':r['cash_only_npv'],
                'delta_cash_only_npv':r['cash_only_npv']-base_result['cash_only_npv']})
    for factor in (0.5,1.5):
        modified=deepcopy(base);modified['exit_revenue_multiple']*=factor
        r=simulate(case['terms'],modified,case['currency'],case['discount_rate_annual'])
        sensitivities.append({'field':'exit_revenue_multiple','factor':factor,'value':modified['exit_revenue_multiple'],
            'status':r['status'],'end_month':r['end_month'],'cash_only_npv':r['cash_only_npv'],
            'delta_cash_only_npv':r['cash_only_npv']-base_result['cash_only_npv']})
    for rate in (0.05,0.15,0.30):
        r=simulate(case['terms'],base,case['currency'],rate)
        sensitivities.append({'field':'annual_discount_rate','value':rate,'status':r['status'],
            'end_month':r['end_month'],'cash_only_npv':r['cash_only_npv'],
            'delta_cash_only_npv':r['cash_only_npv']-base_result['cash_only_npv']})
    (out/'sensitivity.json').write_text(json.dumps({'baseline':base['id'],'scope':'One input at a time; conditional response, not causal attribution or a joint distribution.','rows':sensitivities},indent=2)+'\n',encoding='utf8')
    money=lambda x:f'{x:,.2f}'
    lines=['# Worked example: investment exposure','',
        f'**Evidence status: {case["evidence_status"]}. Currency: {case["currency"]}.**',
        'All demonstration values and weights are supplied assumptions, not observed investment outcomes.','',
        '| Scenario | End month / status | Principal paid | All cash out | Cash received | Cash ROI to horizon | Cash-only NPV | Unrealized mark |',
        '|---|---|---:|---:|---:|---:|---:|---:|']
    for r in result['scenarios']:
        lines.append(f'| {r["id"]} | {r["end_month"]} / {r["status"]} | {money(r["invested_principal"])} | {money(r["cash_outflows"])} | {money(r["cash_receipts"])} | {r["cash_roi_to_horizon"]:.2%} | {money(r["cash_only_npv"])} | {money(r["unrealized_equity_mark"])} |')
    lines+=['','A no-exit cash ROI of -100% means nothing has been paid back within the horizon; it does not declare the remaining claim worthless. Terminal loss probability therefore has bounds.','',
        '## Conditional weighted profile','']
    if result['weighted']:
        percent_keys={'probability_cash_not_recovered_by_horizon','probability_unrecovered_cash_exceeds_budget',
            'probability_unrealized','tail_mass','expected_cash_roi_to_horizon'}
        for k,v in result['weighted'].items():
            if k in percent_keys:value=f'{v:.2%}'
            elif k=='terminal_loss_probability_bounds':value=f'[{v[0]:.2%}, {v[1]:.2%}]'
            elif isinstance(v,(int,float)):value=f'{v:,.2f}'
            else:value=str(v)
            lines.append(f'- `{k}`: {value}')
    else:lines.append('No complete probability weights: weighted statistics are unavailable. Use the scenario envelope.')
    lines+=['','## What changes the example?','',
        '| Input change | Scenario outcome | Change in cash-only NPV |', '|---|---|---:|']
    for r in sorted(sensitivities,key=lambda x:abs(x['delta_cash_only_npv'] or 0),reverse=True):
        outcome=r['status']+(f' at month {r["end_month"]}' if 'end_month' in r else '')
        delta='not computed' if r['delta_cash_only_npv'] is None else money(r['delta_cash_only_npv'])
        lines.append(f'| {r["field"]} = {r["value"]:.4g} | {outcome} | {delta} |')
    lines+=['','## Hand-checkable inverse questions','',
        'Separate simplified illustration: invest 100,000 for 10%, no fees, no follow-on, one receipt after five years, annual hurdle 15%.',
        f'- Required equity proceeds pool for NPV break-even: {required_equity_for_break_even(100000,.1,5,.15):,.2f}.',
        f'- With success receipt 400,000 and failure receipt 10,000, the two-state probability boundary is {two_state_probability_boundary(100000,400000,10000,5,.15):.2%}. This is a required threshold, NOT an estimated chance.',
        '', '## Next measurements, before any real investment interpretation','',
        '1. Bind operating assumptions to cohort/channel evidence; retain source, dates, definitions and uncertainty.',
        '2. Replace simplified common-equity terms with the actual fully diluted cap table and payout rights.',
        '3. Establish whether later financing and a liquidity event are plausible; do not condition every state on successful fundraising.',
        '4. Justify the scenario set, weights, horizon and discount convention independently.',
        '5. Review capacity, collection timing, taxes and failure recovery before transferring this adapter to a real company.',
        '', 'Calculation tests establish software behavior only. No empirical startup forecasting validation has been performed.','']
    (out/'WORKED_EXAMPLE.md').write_text('\n'.join(lines),encoding='utf8')
    print(json.dumps({'scenarios':len(result['scenarios']),'weighted':result['weighted'],
        'statuses':[{k:r[k] for k in ('id','status','end_month','cash_only_npv')} for r in result['scenarios']]},indent=2))

if __name__=='__main__':main()
