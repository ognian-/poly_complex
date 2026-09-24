"""Positive/hostile source binding and authority-clamp checks."""
import copy, gzip, json, unittest
from pathlib import Path
from theory257_route_history_kernels import RouteHistoryKernels, NCD, VAR
from theory257_early_route_kernels import EarlyRouteKernels

class HistoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).resolve().parents[1]
        cls.rows=[json.loads(x) for x in gzip.open(root/'adjudication/theory257/selected-records-v1.jsonl.gz','rt')]
        cls.h=RouteHistoryKernels(root);cls.e=EarlyRouteKernels(root)
    def row(self,prefix):return next(r for r in self.rows if r['record_id'].startswith(prefix))
    def test_ncd_proposal_is_not_native_proof(self):
        r=self.h.adjudicate(self.row('NCD-SEARCH-'))
        self.assertTrue(r['record_role_verified']);self.assertFalse(r['mathematical_claim_verified'])
        self.assertTrue(r['target_test'])
    def test_cnl_query_bound(self):
        row=self.row('CNL-BLIND-ROUTE-');p=copy.deepcopy(row['payload']);p['witness']['route']['query']='forged'
        with self.assertRaises(ValueError):self.h.generic_blind(p,row,p['evidence'])
    def test_ncd_wrong_operator_rejected(self):
        row=self.row('NCD-SEARCH-');p=copy.deepcopy(row['payload']);p['operator']='forged'
        with self.assertRaises(ValueError):self.h.generic_blind(p,row,NCD)
    def test_signature_wrong_endpoint_rejected(self):
        p=copy.deepcopy(self.row('VA-REVIEW-')['payload']);p['signature']+='forged'
        with self.assertRaises(ValueError):self.h.signature(p,VAR)
    def test_typed_execution_not_math(self):
        r=self.h.adjudicate(self.row('RRSJ-SEARCH-'))
        self.assertTrue(r['record_role_verified']);self.assertFalse(r['mathematical_claim_verified'])
        self.assertIn('fresh_grammar_execution',r['retained_claim'])
    def test_residual_minimum_has_actual_math_scope(self):
        row=next(r for r in self.rows if r['payload'].get('role')=='residual-minimality')
        r=self.h.adjudicate(row);self.assertTrue(r['mathematical_claim_verified'])
        self.assertIn('minimum_uniform_alphabet',r['retained_claim'])
    def test_payload_mutation_not_hidden_by_metadata(self):
        row=copy.deepcopy(self.row('T119:ATLAS:'));row['payload']['status']='proved-everything'
        self.assertFalse(self.e.adjudicate(row)['record_role_verified'])
    def test_family_heldout_clamped(self):
        r=self.e.adjudicate(self.row('ATLAS:T127:heldout-validation:'))
        self.assertTrue(r['record_role_verified']);self.assertFalse(r['mathematical_claim_verified'])
        self.assertIn('family lookup',r['retained_claim']['operative_scope'])
    def test_family_heldout_wrong_result_rejected(self):
        p=copy.deepcopy(self.row('ATLAS:T127:heldout-validation:')['payload']);p['payload']['result']='native-discovery'
        with self.assertRaises(ValueError):self.e.mixed(127,p)
    def test_exact_lean_not_name_upgrade(self):
        row=next(r for r in self.rows if r['record_id']=='ATLAS:T127:lean:002')
        r=self.e.adjudicate(row);self.assertTrue(r['record_role_verified'])
        self.assertIn('1161 - 144 = 1017',r['retained_claim']['declaration']);self.assertFalse(r['mathematical_claim_verified'])
    def test_bivariant_two_debts_not_filler(self):
        row=next(r for r in self.rows if r['payload'].get('role')=='Theory122 reflective route' and r['payload'].get('payload',{}).get('pass')=='B11')
        r=self.e.adjudicate(row);self.assertTrue(r['record_role_verified']);self.assertIn('square not filled',r['retained_claim']['operative_scope'])
    def test_all_history_instances(self):
        results=[self.h.adjudicate(r) for r in self.rows if self.h.matches(r)]
        self.assertEqual(len(results),2383);self.assertTrue(all(r['record_role_verified'] for r in results))
        self.assertEqual(sum(r['mathematical_claim_verified'] for r in results),49)
    def test_all_early_instances(self):
        results=[self.e.adjudicate(r) for r in self.rows if self.e.matches(r)]
        self.assertEqual(len(results),460);self.assertTrue(all(r['record_role_verified'] for r in results))
        self.assertFalse(any(r['mathematical_claim_verified'] for r in results))

if __name__=='__main__':unittest.main()
