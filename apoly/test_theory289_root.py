import unittest
from pathlib import Path
import json
import sympy as s
from theory289_spectral import recover,coefficients,I,ball
from theory289_mellin import unequal_contour,residue_polynomial,ELL
from theory289_native import engine
from theory269_live_search import catalogue
ROOT=Path(__file__).resolve().parents[1]
class RootTests(unittest.TestCase):
    def test_unknown_scale_identity(self):
        self.assertEqual(recover(coefficients((),s.Rational(3,2),s.I,I,1),0),((),s.Rational(9,4),36))
    def test_short_words(self):
        for w in ball(1):self.assertEqual(recover(coefficients(w,2,1,I,2),1)[0],w)
    def test_missing_support_rejects(self):
        with self.assertRaises(ValueError):recover(coefficients((1,),1,1,I,1),1)
    def test_zero_scale_rejects(self):
        with self.assertRaises(ValueError):recover(coefficients((1,),0,1,I,2),1)
    def test_unequal_gamma_keeps_constant(self):
        self.assertEqual(s.expand(residue_polynomial(1,2)),s.EulerGamma-ELL)
    def test_balanced_residue(self):
        self.assertEqual(s.expand(residue_polynomial(2,2)),-ELL)
    def test_literal_services_count(self):
        e=engine(catalogue());self.assertEqual((len(e._rules),len(e._interfaces)),(96,102))
    def test_ac_actual_accounting(self):
        r=json.loads((ROOT/'theory289-ac.json').read_text())
        self.assertEqual(sum(p['proposal_prefix_step_evaluations'] for p in r['proposal_queues']),792)
        for row in r['cases']:
            for arm in row['arms'].values():self.assertLessEqual(sum(a['native_calls_total'] for a in arm['attempts']),row['budget'])
    def test_all_gamma_native_bounds(self):
        r=json.loads((ROOT/'theory289-mellin.json').read_text())
        self.assertEqual(len(r['checks']),16)
        for p in r['packets']:
            self.assertEqual(p['required_jet'],p['pole_order']-1)
            self.assertEqual(p['value_of_either_contour'],'not constructed')
    def test_no_native_source_bindings(self):
        r=json.loads((ROOT/'theory289-native-probes.json').read_text());self.assertEqual(r['source_record_bindings'],0)
if __name__=='__main__':unittest.main()
