import unittest
from fractions import Fraction
from theory270_hodge import acted,odd,boundary,packet

class CycleTests(unittest.TestCase):
    def test_full_orbit(self):
        c=boundary();self.assertEqual(acted(c),c);self.assertEqual(odd(c),{})
    def test_finite_degrees(self):
        p=packet();self.assertEqual(p['each_quotient_graph_pullback_degree'],64)
        self.assertEqual(p['cone_count'],16);self.assertEqual(p['unsigned_multiplicity_sum'],32)
    def test_involution(self):
        c=boundary([1,3,4,7]);self.assertEqual(acted(acted(c)),c)
    def test_missing_tail(self):self.assertEqual(len(odd(boundary([1,1,0,1]))),4)
    def test_asymmetry(self):
        c=odd(boundary([1,1,2,1]));self.assertTrue(c)
        self.assertEqual(acted(c),{k:-v for k,v in c.items()})
    def test_even_changed_profile(self):self.assertEqual(odd(boundary([3,2,3,2])),{})
    def test_label_guard(self):
        with self.assertRaises(ValueError):boundary([1,1])
if __name__=='__main__':unittest.main()
