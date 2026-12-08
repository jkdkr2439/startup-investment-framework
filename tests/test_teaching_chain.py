import copy
import json
from pathlib import Path
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))
from investment_model import ModelError, evaluate
from teaching_chain import build_case, bind_conversion, run_chain


class TeachingChainTests(unittest.TestCase):
    def setUp(self):
        self.template=json.loads((ROOT/'examples/synthetic_case.json').read_text())
        self.case,self.records,self.transfer=build_case(self.template)

    def test_better_seed_can_fail_before_funding(self):
        result=run_chain(self.template)
        a,b,c=result['output']['scenarios']
        self.assertGreater(result['profiles'][1]['seed']['conversion'],result['profiles'][0]['seed']['conversion'])
        self.assertEqual(a['end_month'],60)
        self.assertLess(b['end_month'],12)
        self.assertLess(b['cash_only_npv'],a['cash_only_npv'])
        self.assertEqual(c['end_month'],60)
        self.assertIsNone(result['output']['weighted'])

    def test_omitting_cost_changes_conclusion(self):
        original=evaluate(self.case)['scenarios'][1]
        self.case['scenarios'][1]['operating']['fixed_cost']=12000
        omitted=evaluate(self.case)['scenarios'][1]
        self.assertLess(original['end_month'],12)
        self.assertEqual(omitted['end_month'],60)
        self.assertGreater(omitted['cash_only_npv'],0)

    def test_reject_unit_window_cohort_and_definition_mismatch(self):
        for field,value in [('unit','percent'),('window_days',90),('cohort','different-segment'),('definition','trial / visitors')]:
            record=copy.deepcopy(self.records[0]);record[field]=value
            with self.subTest(field=field),self.assertRaises(ModelError):
                bind_conversion(record,self.transfer)

    def test_reject_inconsistent_counts_and_zero_denominator(self):
        for field,value in [('paid',81),('contacts',0),('paid',1001),('contacts',True)]:
            record=copy.deepcopy(self.records[0]);record[field]=value
            with self.subTest(field=field),self.assertRaises(ModelError):
                bind_conversion(record,self.transfer)

    def test_reject_missing_and_laundered_observation(self):
        for patch in [dict(status='missing',value=None),dict(status='observed',data_state='D0'),dict(source=None)]:
            record=copy.deepcopy(self.records[0]);record.update(patch)
            with self.subTest(patch=patch),self.assertRaises(ModelError):
                bind_conversion(record,self.transfer)

    def test_no_transfer_without_assumption(self):
        for transfer in [{},dict(target='operating.monthly_churn',stationarity_assumption='assumed')]:
            with self.assertRaises(ModelError):bind_conversion(self.records[0],transfer)

    def test_fixture_is_not_mutated(self):
        before=copy.deepcopy(self.template)
        run_chain(self.template)
        self.assertEqual(self.template,before)


if __name__=='__main__':unittest.main()
