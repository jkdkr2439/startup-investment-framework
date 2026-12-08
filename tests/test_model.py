import copy
import hashlib
import json
import math
from pathlib import Path
import random
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from investment_model import (ModelError,evaluate,simulate,npv,annual_irr,
    diluted_ownership,waterfall,tail_mean_loss,validate_measurement,
    required_equity_for_break_even,two_state_probability_boundary)


def simple_case():
    terms=dict(initial_investment=100,initial_pre_money=0,initial_company_raise=100,
        initial_company_cash=0,upfront_investor_fee=0,monthly_investor_admin_cash=0,
        monthly_investor_hours=0,hourly_shadow_value=None,security='common',preference_multiple=0)
    op=dict(initial_customers=0,eligible_prospects=100,acquisition_spend=0,cost_per_lead=1,
        conversion=0,monthly_churn=0,capacity=100,monthly_price=0,
        variable_cost_per_customer=0,fixed_cost=0,monthly_capex=0,monthly_cash_tax=0,
        monthly_working_capital_increase=0)
    scenario=dict(id='one',currency='USD',probability=1,probability_basis='synthetic',
        assumptions=['synthetic'],months=12,operating=op,rounds=[],forced_failure_month=None,
        exit_mode='sale',exit_revenue_multiple=0,failure_asset_value=0,debt_at_exit=0,
        exit_transaction_cost=0,investor_exit_tax=0)
    return dict(version='0.2',currency='USD',period_unit='month',evidence_status='synthetic',
        discount_rate_annual=0.1,discount_rate_basis='test',loss_budget=50,tail_mass=0.05,
        terms=terms,scenarios=[scenario])


def run(case):return evaluate(case)['scenarios'][0]


class Arithmetic(unittest.TestCase):
    def test_monthly_discount_uses_year_fraction(self):
        self.assertAlmostEqual(npv([(0,-100),(12,110)],.1),0)
        self.assertAlmostEqual(npv([(6,100)],.21),100/1.1)

    def test_irr_unique_and_nonconventional(self):
        self.assertAlmostEqual(annual_irr([(0,-100),(24,121)])['value'],.1)
        self.assertEqual(annual_irr([(0,-100),(12,230),(24,-132)])['status'],'nonconventional_not_solved')
        self.assertIsNone(annual_irr([(0,-100),(12,0)])['value'])

    def test_long_horizon_irr_avoids_bracket_overflow(self):
        self.assertAlmostEqual(annual_irr([(0,-100),(1200,200)])['value'],2**.01-1)

    def test_dilution_and_pro_rata(self):
        self.assertAlmostEqual(diluted_ownership(.2,1000,250,0),.16)
        self.assertAlmostEqual(diluted_ownership(.2,1000,250,50),.2)
        with self.assertRaises(ModelError):diluted_ownership(.2,1000,250,251)

    def test_preference_conversion_and_participation(self):
        self.assertEqual(waterfall(500,.2,'single_nonparticipating_preferred',200,1)['investor'],200)
        self.assertEqual(waterfall(2000,.2,'single_nonparticipating_preferred',200,1)['investor'],400)
        self.assertEqual(waterfall(500,.2,'single_uncapped_participating_preferred',200,1)['investor'],260)
        self.assertEqual(waterfall(100,.2,'single_nonparticipating_preferred',200,1)['investor'],100)

    def test_waterfall_conserves_across_boundary_states(self):
        rng=random.Random(8)
        for _ in range(100):
            equity=rng.uniform(0,10000);alpha=rng.uniform(.01,1);basis=rng.uniform(0,1000)
            for kind in ('common','single_nonparticipating_preferred','single_uncapped_participating_preferred'):
                result=waterfall(equity,alpha,kind,basis,2)
                self.assertAlmostEqual(sum(result.values()),equity)
                self.assertGreaterEqual(result['investor'],0)
                self.assertLessEqual(result['investor'],equity+1e-9)

    def test_fractional_tail_boundary(self):
        self.assertAlmostEqual(tail_mean_loss([(100,.1),(50,.4),(0,.5)],.2),75)
        self.assertAlmostEqual(tail_mean_loss([(100,.1),(50,.4),(0,.5)],1),30)

    def test_inverse_questions_are_thresholds_not_estimates(self):
        self.assertEqual(required_equity_for_break_even(100,.1,0,0),1000)
        self.assertAlmostEqual(two_state_probability_boundary(100,200,0,0,0),.5)
        self.assertGreater(two_state_probability_boundary(100,50,0,0,0),1)
        with self.assertRaises(ModelError):required_equity_for_break_even(100,0,5,.1)


class OperatingAndInvestorBoundaries(unittest.TestCase):
    def test_no_income_no_cost_returns_same_cash_but_time_cost(self):
        r=run(simple_case())
        self.assertEqual(r['cash_receipts'],100)
        self.assertEqual(r['cash_roi_to_horizon'],0)
        self.assertAlmostEqual(r['cash_only_npv'],-100+100/1.1)

    def test_enterprise_value_cash_and_equity_are_separate(self):
        c=simple_case();c['terms']['initial_pre_money']=100
        s=c['scenarios'][0];s['operating'].update(initial_customers=10,monthly_price=10)
        s['exit_revenue_multiple']=1
        r=run(c)
        self.assertEqual(r['terminal_enterprise_value'],1200)
        self.assertEqual(r['terminal_company_cash'],1300)
        self.assertEqual(r['cash_receipts'],1250)

    def test_financing_is_not_revenue(self):
        c=simple_case();c['scenarios'][0]['rounds']=[dict(month=3,pre_money=400,company_raise=100,investor_subscription=0,security='common')]
        r=run(c)
        self.assertEqual(sum(t['revenue'] for t in r['trace']),0)
        self.assertEqual(r['terminal_company_cash'],200)
        self.assertEqual(r['final_ownership'],.8)
        self.assertEqual(r['cash_receipts'],160)

    def test_insolvency_stops_and_unpaid_costs_precede_equity(self):
        c=simple_case();s=c['scenarios'][0]
        s['operating']['fixed_cost']=60;s['failure_asset_value']=50
        s['rounds']=[dict(month=3,pre_money=100,company_raise=100,investor_subscription=100,security='common')]
        r=run(c)
        self.assertEqual(r['end_month'],2)
        self.assertEqual(r['invested_principal'],100)
        self.assertEqual(r['unpaid_operating_obligations'],20)
        self.assertEqual(r['cash_receipts'],30)
        self.assertEqual(r['terminal_cash_profit'],-70)

    def test_no_exit_is_unrealized_not_total_loss(self):
        c=simple_case();c['scenarios'][0]['exit_mode']='no_exit'
        result=evaluate(c);r=result['scenarios'][0]
        self.assertEqual(r['cash_receipts'],0)
        self.assertEqual(r['unrealized_equity_mark'],100)
        self.assertIsNone(r['terminal_cash_profit'])
        self.assertEqual(result['weighted']['terminal_loss_probability_bounds'],[0,1])
        self.assertEqual(result['weighted']['probability_cash_not_recovered_by_horizon'],1)

    def test_capacity_prospect_limit_and_missing_cac(self):
        c=simple_case();s=c['scenarios'][0]
        s['operating'].update(acquisition_spend=1,cost_per_lead=.01,conversion=1,capacity=3,eligible_prospects=5)
        r=run(c)
        self.assertEqual(r['trace'][0]['leads'],5)
        self.assertEqual(r['trace'][0]['new_customers'],3)
        self.assertEqual(r['trace'][1]['leads'],0)
        self.assertIsNone(r['trace'][1]['acquisition_cost_per_new_customer'])

    def test_company_cash_conservation(self):
        c=simple_case();s=c['scenarios'][0];s['operating'].update(fixed_cost=30,acquisition_spend=1)
        for t in run(c)['trace']:
            self.assertAlmostEqual(t['opening_cash']+t['company_raise']+t['revenue']-
                t['operating_cost']-t['other_cash_cost']+t['unpaid_obligations'],t['closing_cash'])

    def test_investor_trace_reconciles_and_fees_differ_from_principal(self):
        c=simple_case();c['terms'].update(upfront_investor_fee=5,monthly_investor_admin_cash=1)
        r=run(c)
        self.assertEqual(r['cash_outflows'],117)
        self.assertEqual(r['gross_principal_moic_to_horizon'],1)
        self.assertLess(r['cash_roi_to_horizon'],0)
        self.assertAlmostEqual(sum(f['amount'] for f in r['cash_flows']),r['cash_net_to_horizon'])

    def test_unknown_time_value_is_not_zero(self):
        c=simple_case();c['terms']['monthly_investor_hours']=2
        r=run(c)
        self.assertEqual(r['investor_hours'],24)
        self.assertIsNone(r['economic_npv_including_time'])
        c['terms']['hourly_shadow_value']=10
        r=run(c);self.assertLess(r['economic_npv_including_time'],r['mark_inclusive_npv'])

    def test_higher_cost_cannot_increase_cash_on_fixed_survival_route(self):
        a=simple_case();b=copy.deepcopy(a);b['scenarios'][0]['operating']['fixed_cost']=1
        self.assertLess(run(b)['cash_only_npv'],run(a)['cash_only_npv'])

    def test_preferred_later_round_is_rejected(self):
        c=simple_case();c['terms'].update(security='single_nonparticipating_preferred',preference_multiple=1)
        c['scenarios'][0]['rounds']=[dict(month=3,pre_money=100,company_raise=10,investor_subscription=0,security='common')]
        with self.assertRaises(ModelError):run(c)


class EvidenceAndRisk(unittest.TestCase):
    def test_absent_probabilities_yield_no_weighted_risk(self):
        c=simple_case();c['scenarios'][0]['probability']=None
        result=evaluate(c);self.assertIsNone(result['weighted']);self.assertIn('cash_only_npv',result['envelope'])

    def test_invalid_weights_rejected_not_normalized(self):
        c=simple_case();c['scenarios'][0]['probability']=.7
        with self.assertRaises(ModelError):evaluate(c)

    def test_duplicates_and_currency_mismatch_rejected(self):
        c=simple_case();c['scenarios'].append(copy.deepcopy(c['scenarios'][0]))
        with self.assertRaises(ModelError):evaluate(c)
        c=simple_case();c['scenarios'][0]['currency']='VND'
        with self.assertRaises(ModelError):evaluate(c)

    def test_missing_nonfinite_bool_and_unknown_inputs_rejected(self):
        for value in (None,float('nan'),float('inf'),True):
            c=simple_case();c['scenarios'][0]['operating']['conversion']=value
            with self.assertRaises(ModelError):evaluate(c)
        c=simple_case();del c['terms']['initial_investment']
        with self.assertRaises(ModelError):evaluate(c)
        c=simple_case();c['terms']['guarantee']=100
        with self.assertRaises(ModelError):evaluate(c)

    def test_permanent_loss_bounds_with_unresolved_state(self):
        c=simple_case();s=c['scenarios'][0];s.update(probability=.25,forced_failure_month=1,exit_transaction_cost=100)
        other=copy.deepcopy(s);other.update(id='open',probability=.75,forced_failure_month=None,exit_mode='no_exit',exit_transaction_cost=0)
        c['scenarios'].append(other)
        result=evaluate(c)
        self.assertEqual(result['weighted']['terminal_loss_probability_bounds'],[.25,1])

    def test_evidence_gateway(self):
        r=dict(value=.2,unit='fraction/month',frame='customer_cohort',currency=None,
            measurement_type='Q1',data_state='D0',status='observed',source='cohort-001',as_of='2026-12-08',definition='Paid customer churn, monthly cohort')
        self.assertEqual(validate_measurement(r,'fraction/month','customer_cohort'),.2)
        with self.assertRaises(ModelError):validate_measurement(r,'fraction/year','customer_cohort')
        bad=copy.deepcopy(r);bad['source']=None
        with self.assertRaises(ModelError):validate_measurement(bad,'fraction/month','customer_cohort')
        bad=copy.deepcopy(r);bad.update(value=None,status='missing',data_state='D1')
        with self.assertRaises(ModelError):validate_measurement(bad,'fraction/month','customer_cohort')


class EndToEnd(unittest.TestCase):
    def test_demo_trace_and_probability_reconciliation(self):
        root=Path(__file__).resolve().parents[1]
        case=json.loads((root/'examples/synthetic_case.json').read_text())
        r=evaluate(case)
        self.assertEqual(len(r['scenarios']),4)
        self.assertEqual(r['scenarios'][0]['end_month'],16)
        for row in r['scenarios']:
            self.assertAlmostEqual(row['cash_receipts']-row['cash_outflows'],row['cash_net_to_horizon'])
            self.assertAlmostEqual(sum(row['equity_allocation'].values()),row['equity_pool'])
            for t in row['trace']:
                self.assertAlmostEqual(t['opening_cash']+t['company_raise']+t['revenue']-
                    t['operating_cost']-t['other_cash_cost']+t['unpaid_obligations'],t['closing_cash'])
        self.assertAlmostEqual(r['weighted']['probability_cash_not_recovered_by_horizon'],.45)
        json.dumps(r,allow_nan=False)

    def test_registry_formula_dependencies_resolve(self):
        root=Path(__file__).resolve().parents[1]
        variables=json.loads((root/'registry/variables.json').read_text())
        formulas=json.loads((root/'registry/formulas.json').read_text())
        systems=json.loads((root/'registry/systems.json').read_text())
        vids={v['id'] for v in variables};sids={s['id'] for s in systems['nodes']}
        self.assertEqual(len(vids),len(variables))
        for v in variables:self.assertIn(v['system'],sids)
        for f in formulas:self.assertTrue(set(f['input_leaf_ids'])<=vids)
        for s in systems['nodes']:self.assertIn(s['parent'],sids|{'portfolio'})

    def test_original_concept_remains_unchanged(self):
        source=Path(__file__).resolve().parents[1]/'startup-investment-framework-v0.1.md'
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(),
                         'decc1ae822d93986cb165fed7c29d099131cb844a0018d26f91e68fe8f7da9e3')


if __name__=='__main__':unittest.main()
