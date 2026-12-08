"""Bounded synthetic measurement-to-scenario bridge, not a general evidence engine."""
import copy
import math
from investment_model import ModelError, integer, validate_measurement, evaluate

FRAME = 'qualified-first-contact-v1'
COHORT = 'synthetic-segment-S'
DEFINITION = 'unique paid accounts within 30 days / unique qualified first contacts'


def measurement(identifier, paid, contacts):
    return dict(id=identifier, value=paid/contacts, paid=paid, contacts=contacts,
                unit='fraction', frame=FRAME, currency=None,
                measurement_type='Q1', data_state='D2', status='assumed',
                source='authored synthetic teaching fixture', as_of='2026-12-08',
                definition=DEFINITION, cohort=COHORT, window_days=30,
                synthetic=True, uncertainty='No empirical sampling claim.')


def bind_conversion(record, transfer):
    """Reject definition mismatch; acceptance never establishes representativeness."""
    gateway_fields = ('value','unit','frame','currency','measurement_type','data_state',
                      'status','source','as_of','definition')
    q = validate_measurement({k:record.get(k) for k in gateway_fields}, 'fraction', FRAME)
    if record.get('definition') != DEFINITION:
        raise ModelError('Conversion definition mismatch')
    if record.get('cohort') != COHORT or record.get('window_days') != 30:
        raise ModelError('Conversion cohort/window mismatch')
    if record.get('synthetic') is not True or record.get('status') != 'assumed' or record.get('data_state') != 'D2':
        raise ModelError('Teaching fixture must remain synthetic assumed/D2')
    if not record.get('source') or not record.get('as_of'):
        raise ModelError('Teaching provenance required')
    total = integer(record.get('contacts'), 'contacts', 1)
    paid = integer(record.get('paid'), 'paid', 0, total)
    if not math.isclose(q, paid/total, rel_tol=0, abs_tol=1e-12):
        raise ModelError('Conversion inconsistent with numerator and denominator')
    if transfer.get('target') != 'operating.conversion' or not transfer.get('stationarity_assumption'):
        raise ModelError('Explicit conversion transfer assumption required')
    return q


def build_case(template):
    case = copy.deepcopy(template)
    base = next(s for s in case['scenarios'] if s['id'] == 'base_sale')
    records = [measurement('M-base', 80, 1000), measurement('M-variant', 110, 1000)]
    transfer = dict(target='operating.conversion',
                    stationarity_assumption='Assume the synthetic 30-day segment rate transfers to every monthly contact cohort; unverified.',
                    billing_assumption='Adapter bills conversions within the acquisition month; this is a timing approximation.')
    variants = [('baseline', records[0], 12000), ('expensive_variant', records[1], 28000),
                ('revised_variant', records[1], 14000)]
    case['evidence_status'] = 'SYNTHETIC teaching fixture; no observed company or executed experiment'
    case['scenarios'] = []
    for identifier, record, fixed in variants:
        s = copy.deepcopy(base)
        s.update(id=identifier, probability=None, probability_basis=None)
        s['operating']['conversion'] = bind_conversion(record, transfer)
        s['operating']['fixed_cost'] = fixed
        s['assumptions'] = ['SYNTHETIC: all counts, costs, terms and exit values are authored assumptions.',
                            transfer['stationarity_assumption'], transfer['billing_assumption'],
                            'Intervention delivery cost enters fixed cost; acquisition spend remains separate.',
                            'Revision is authored manually; no autonomous learner or causal effect estimate.',
                            'The 28000 cost was selected after exploratory synthetic cost checks to demonstrate a failure boundary; not preregistered evidence.']
        case['scenarios'].append(s)
    return case, records, transfer


def run_chain(template):
    case, records, transfer = build_case(template)
    output = evaluate(case)
    profiles = []
    for scenario, result in zip(case['scenarios'], output['scenarios']):
        profiles.append(dict(id=result['id'],
            seed=dict(conversion=scenario['operating']['conversion'], status='synthetic assumption',
                      causal_effect=None, retention_evidence=None),
            growth=dict(status=result['status'], end_month=result['end_month'],
                        fixed_cost=scenario['operating']['fixed_cost'],
                        evidence='deterministic model output conditional on supplied assumptions'),
            harvest={k: result[k] for k in ['cash_outflows','cash_receipts','cash_only_npv','final_ownership','unrealized_equity_mark']},
            blocked_claims=['real demand uplift','general scalability','investment probability']))
    exploration=[]
    for fixed in (20000,22000,25000,28000,30000):
        explored=copy.deepcopy(case)
        explored['scenarios']=[explored['scenarios'][1]]
        explored['scenarios'][0]['operating']['fixed_cost']=fixed
        r=evaluate(explored)['scenarios'][0]
        exploration.append(dict(fixed_cost=fixed,end_month=r['end_month'],cash_only_npv=r['cash_only_npv']))
    return dict(inputs=case, measurements=records, binding=transfer, output=output, profiles=profiles,
                exploratory_cost_checks=exploration,
                revision_log=[
                    dict(id='R1', trigger='Higher conversion alone does not establish investor benefit.',
                         action='Include intervention cost and simulate expensive_variant.', author='human-directed synthetic design'),
                    dict(id='R2', trigger='Inspect expensive_variant cash shortfall before scheduled month-12 round.',
                         action='Propose lower fixed cost of 14000 and rerun; unchanged conversion is an unverified assumption.',
                         next_test='Measure whether conversion and quality persist under the lower-cost delivery process.')])
