import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory314_finite import tropical,quotient,quotient_form

class Finite(unittest.TestCase):
    def test_escape_counts_with_multiplicity(self):
        x=tropical()['escape']
        self.assertEqual(x['generic_mixed_volume'],x['persistent_limit_points']+x['escaped_branches'])
        self.assertNotEqual(x['generic_mixed_volume'],x['persistent_limit_points']+1)
        self.assertEqual(x['initial_multiplicity'],2)

    def test_trace_guard(self):
        self.assertEqual(tropical()['trace']['critical_values'],[-2,2])
        self.assertIn('proper opposite-pair',tropical()['trace']['hostile'])

    def test_quotient_is_not_a_cohomology_class(self):
        q=quotient()
        self.assertEqual(q['weight2_cokernel_dimension'],1)
        self.assertEqual(q['witness_residual'],2)
        self.assertIn('not closed',q['exterior_derivative'])

    def test_closedness_exactly_restores_weight2_descent(self):
        q=quotient_form([2,3,3,4])
        self.assertTrue(q['Kahler_realizable'])
        self.assertEqual(q['quotient_primitive_coefficients'],['1','3','2'])
        self.assertFalse(quotient_form([0,-1,1,0])['Kahler_realizable'])
        with self.assertRaises(ValueError):quotient_form([True,0,0,0])

if __name__=='__main__':unittest.main()
