import unittest
from theory262_atiyah import *


class AtiyahTest(unittest.TestCase):
    def test_six_actual_curved_identities(self):
        r=compute()
        self.assertTrue(all(x['curvature_entries']==8 for x in r['tensor_derivatives']))
        self.assertEqual(r['nonzero_dq_u_entries'],2)
        self.assertFalse(r['same_object_E11_global_map_constructed'])

    def test_laurent_derivative_product_rule(self):
        _,_,c=twisted_rank_one()
        for j in (2,3):
            self.assertEqual(derivative(mul(c,c),j),scale(mul(c,derivative(c,j)),2))

    def test_wrong_sign_breaks_curvature(self):
        e,w,_=twisted_rank_one();a=dm(e,0)
        self.assertNotEqual(plus(times(e,a),matrix_scale(times(a,e),-1)),diagonal(derivative(w,0),4))

    def test_roots_not_geometric_variables(self):
        with self.assertRaises(ValueError):derivative(one(),6)


if __name__=='__main__':unittest.main()
