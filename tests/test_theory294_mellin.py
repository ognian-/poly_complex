import unittest
import sympy as s
from theory294_mellin import audit,ratio_jet,schwarzian,period_service,product_heat,u
class MellinReceiver(unittest.TestCase):
    def test_exact_period(self):self.assertEqual(audit()['two_normalized_ratios_equal_through_order'],11)
    def test_initial_conditions(self):
        r=ratio_jet(1,7)
        self.assertEqual(r.subs(u,0),0);self.assertEqual(s.diff(r,u).subs(u,0),1)
        self.assertEqual(s.diff(r,u,2).subs(u,0),0)
    def test_wrong_period_block(self):
        with self.assertRaises(ValueError):ratio_jet(2)
    def test_no_false_Betti_cast(self):
        with self.assertRaises(ValueError):period_service({'block':1,'order':3,'receiver':'arbitrary-Betti-class','coefficient':'Q'})
    def test_simple_pole(self):
        r=product_heat({'shape_a':'1','shape_b':'2','power_a':'1','power_b':'1','receiver':'independent-gamma-product-positive-trace','coefficient':'Q'})
        self.assertEqual(r['leading_large_time'],{'exponent':'1','log_degree':0,'coefficient':'1'})
    def test_bad_positivity(self):
        with self.assertRaises(ValueError):product_heat({'shape_a':'-1','shape_b':'1','power_a':'1','power_b':'1','receiver':'independent-gamma-product-positive-trace','coefficient':'Q'})
if __name__=='__main__':unittest.main()
