import unittest
from theory318_transfer import receive_packet,fixture,calc
from fractions import Fraction as Q

class Transfer(unittest.TestCase):
    def test_all_arities(self):self.assertTrue(calc()['all_arity_equations'])
    def test_forced_coefficient(self):
        for q in [Q(0),Q(2),Q(-1),Q(1,2)]:
            self.assertIn(['y','x^2'],calc(q)['arity2_failures'])
    def test_strict_not_claimed(self):
        r=receive_packet(fixture());self.assertFalse(r['strict_unary_inverse_exists']);self.assertFalse(r['actual_geometric_DB_comparison'])
    def test_guards(self):
        for b in [{'p2_scale':True},{'coefficient':'C'},{'receiver':'S,T'},{'extra':1}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**b})

if __name__=='__main__':unittest.main()
