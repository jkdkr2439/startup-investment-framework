"""A public-evidence boundary and hypothetical reverse valuation, not a fair value."""
from pathlib import Path
import hashlib,json,math,sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'src'))
from investment_model import required_equity_for_break_even,npv,annual_irr

sources={
 'D1':{'url':'https://www.discoveryloop.com/','kind':'primary_company_description','published':None},
 'D2':{'url':'https://www.discoveryloop.com/blog/announcing-discovery-loop/','kind':'primary_company_announcement','published':'2026-08-05'},
 'D3':{'url':'https://www.discoveryloop.com/blog/our-seed-round/','kind':'primary_company_update','published':'2026-12-02'},
 'D4':{'url':'https://www.investing.com/news/stock-market-news/exgoogle-chief-scientist-jeff-deans-ai-startup-discovery-loop-raises-12-billion-in-seed-round-5062276','kind':'Reuters_repeating_company_statement','published':'2026-12-02'},
 'D5':{'url':'https://www.channelnewsasia.com/business/ai-startup-discovery-loop-seeks-around-50-billion-valuation-business-insider-reports-6379771','kind':'Reuters_relay_of_Business_Insider_talks','published':'2026-09-11'},
 'D6':{'url':'https://ca.investing.com/news/stock-market-news/former-google-chief-scientist-jeff-dean-raises-12-billion-for-ai-startup--ft-4991211','kind':'secondary_account_of_FT_not_original_FT_read','published':'2026-12-02'}}
ledger={'as_of':'2026-12-08','entity':'Discovery Loop, external AI research company',
 'local_concept_paper_is_company_evidence':False,
 'sources':sources,
 'statements':[
  {'id':'seed_total','value':1200000000,'unit':'USD','as_of':'2026-12-02','source':['D3','D4'],'status':'company_reported_closed_funding','not_equivalent_to':['cash_remaining','post_money_valuation','investor_proceeds']},
  {'id':'team_size','value':43,'unit':'people','as_of':'2026-12-02','source':['D3'],'status':'company_reported'},
  {'id':'automated_loops','value':5000,'comparison':'>','unit':'loops','as_of':'2026-12-02','source':['D3'],'status':'self_reported_activity_not_verified_discoveries'},
  {'id':'productivity_claim','value':10,'comparison':'>=','unit':'relative_multiplier','as_of':'2026-12-02','source':['D3'],'status':'self_reported_method_and_baseline_not_supplied'},
  {'id':'historic_valuation_talks','values':[10000000000,50000000000],'unit':'USD','source':['D5'],'status':'reported_talks_not_closed_valuation','pre_or_post_money':'unknown'},
  {'id':'later_qualification','source':['D6'],'status':'secondary_report_disputes_50B_no_replacement_value'}],
 'unresolved':{k:None for k in ('current_confirmed_post_money','current_pre_money','share_price','share_class_rights','paid_customer_count','revenue','gross_margin','compute_spend','cash_remaining','committed_spend','burn_rate','runway','expected_ROI','loss_probability','company_fair_value')},
 'model_applicability':'Recurring-customer adapter not established; do not populate it from headlines.',
 'supported_output':'Evidence gap map and hypothetical reverse-hurdle arithmetic only'}
(HERE/'evidence.json').write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf8')

variables=json.loads((ROOT/'registry/variables.json').read_text(encoding='utf8'))
investor_choices={'terms.initial_investment','terms.upfront_investor_fee','terms.monthly_investor_admin_cash','terms.monthly_investor_hours','terms.hourly_shadow_value','scenario.months','discount_rate_annual','loss_budget','tail_mass'}
coverage=[]
for v in variables:
 key=v['id']
 status='investor_frame_not_supplied' if key in investor_choices else ('operating_adapter_not_established_and_input_unavailable' if key.startswith('operating.') else 'not_established_in_reviewed_sources')
 coverage.append({'variable_id':key,'unit':v['unit'],'value':None,'status':status,'evidence_needed':v['source_needed']})
(HERE/'input_coverage.json').write_text(json.dumps({'scope':'37 leaves of V0.2; completeness is not an investment-quality score','historical_funding_is_not_bound_to_a_new_investment_case':True,'variables':coverage},indent=2)+'\n',encoding='utf8')

ticket=1000000
rows=[]
for entry in (10e9,25e9,50e9):
 for years in (5,8):
  for hurdle in (.15,.25):
   for retained in (.5,.7,1):
    initial=ticket/entry;final=initial*retained
    required=required_equity_for_break_even(ticket,final,years,hurdle)
    receipt=final*required
    residual=npv([(0,-ticket),(int(years*12),receipt)],hurdle)
    assert abs(residual)<1e-7
    assert math.isclose(required,entry*(1+hurdle)**years/retained)
    rows.append({'hypothetical_entry_post_money_usd':entry,'years':years,'annual_hurdle':hurdle,
        'ownership_retained_fraction':retained,'required_distributable_exit_equity_usd':required,
        'ticket_usd':ticket,'initial_ownership':initial,'exit_ownership':final,'receipt_at_hurdle':receipt,
        'npv_residual_check':residual})
receipts=[]
for entry in (10e9,25e9,50e9):
 receipt=ticket/entry*.7*50e9
 irr=annual_irr([(0,-ticket),(60,receipt)])
 assert math.isclose(irr['value'],(receipt/ticket)**.2-1,abs_tol=1e-12)
 receipts.append({'hypothetical_entry_post_money_usd':entry,'hypothetical_exit_equity_usd':50e9,
    'ticket_usd':ticket,'ownership_retained_fraction':.7,'years':5,'cash_receipt':receipt,
    'gross_moic':receipt/ticket,'cash_roi':receipt/ticket-1,'annual_irr':irr['value']})
payload={'status':'HYPOTHETICAL_THRESHOLDS_NOT_COMPANY_VALUATION','probabilities':None,
 'assumptions':['post-money entry values are hypothetical','single common-equity ticket','no further investor contributions','no fees or taxes','no interim distributions','specified ownership dilution','exit value is net distributable equity'],
 'hurdle_grid':rows,'same_exit_different_entry':receipts,
 'provenance':{'engine_sha256':hashlib.sha256((ROOT/'src/investment_model.py').read_bytes()).hexdigest(),
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}}
(HERE/'reverse_hurdles.json').write_text(json.dumps(payload,indent=2,allow_nan=False)+'\n',encoding='utf8')
lines=['# Reverse price hurdles — hypothetical only','',
 'These numbers are neither Discovery Loop\'s current valuation nor predicted exits. They are thresholds under declared assumptions. All money is USD.','',
 '## Required exit equity: five years, 25% annual return','',
 '| Hypothetical entry post-money | No dilution | Retain 70% of original ownership | Retain 50% |',
 '|---|---:|---:|---:|']
for entry in (10e9,25e9,50e9):
 values=[entry*1.25**5/d/1e9 for d in (1,.7,.5)]
 lines.append(f'| {entry/1e9:,.0f} billion | {values[0]:,.2f} billion | {values[1]:,.2f} billion | {values[2]:,.2f} billion |')
lines+=['','The grid covers 36 combinations of entry value, horizon, hurdle and dilution. Every required exit reconciles to zero NPV within numeric tolerance.','',
 '## Same successful company exit, different investor outcomes','',
 'Assume a USD 1 million ticket, 70% ownership retention, a USD 50 billion distributable equity exit in five years, no extra investment, fees or taxes. This is not a prediction.','',
 '| Hypothetical entry post-money | Cash received | Gross MOIC | Cash ROI | Annual IRR |',
 '|---|---:|---:|---:|---:|']
for r in receipts:
 lines.append(f'| {r["hypothetical_entry_post_money_usd"]/1e9:,.0f} billion | {r["cash_receipt"]:,.0f} | {r["gross_moic"]:.2f}x | {r["cash_roi"]:.1%} | {r["annual_irr"]:.2%} |')
lines+=['','The company outcome alone does not identify investor return: entry price and retained rights matter. Buying at a higher price can result in a loss even at the same terminal company equity value.','',
 'No probabilities are supplied, so there is no expected return or loss probability. Real preferred terms, follow-on cash calls and fees would require the full dated waterfall. See [evidence review](REPORT.md).','']
(HERE/'REVERSE_HURDLES.md').write_text('\n'.join(lines),encoding='utf8')
(HERE/'validation.json').write_text(json.dumps({'status':'PASS','hurdle_cases':len(rows),'receipt_irr_checks':len(receipts),'unresolved_values_remain_null':all(v is None for v in ledger['unresolved'].values()),'company_valuation_produced':False,'probabilities_invented':False,'inputs_covered':len(coverage)},indent=2)+'\n',encoding='utf8')
print(json.dumps({'hurdle_cases':len(rows),'sample_hurdle_10B_25pct_5yr_70pct':10e9*1.25**5/.7,'same_exit_different_entry':receipts},indent=2))
