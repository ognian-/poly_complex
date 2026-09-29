import unittest
from fractions import Fraction as Q
from theory318_metric import receive_packet,fixture,minimize,quotient,nearest

class TwoBoundary(unittest.TestCase):
    def test_all_classes(self):
        for p in range(176):
            for q in range(4):
                a=minimize([p,q]);self.assertEqual(a,minimize([p,q],'x-first'));self.assertEqual(a,minimize([p,q],'y-first'))
    def test_large_signed(self):
        for b in [[2**100,-2**96],[-17,29],[0,0]]:
            r=receive_packet({**fixture(),'boundary':b});self.assertTrue(r['orders_agree'])
    def test_periods(self):
        for b in [[1,1],[-19,17],[2,3]]:
            self.assertEqual(quotient(b),quotient([b[0]+32,b[1]+4]))
            self.assertEqual(minimize(b)['correction'],minimize([b[0]+176,b[1]])['correction'])
    def test_noncyclic(self):
        self.assertEqual(quotient([176,0]),[0,0]);self.assertNotEqual(quotient([88,0]),[0,0])
        self.assertNotEqual(quotient([0,1]),[0,0]);self.assertNotEqual(quotient([0,4]),[0,0])
    def test_ties(self):self.assertEqual(nearest(Q(1,2)),[0,1])
    def test_guards(self):
        for bad in [{'boundary':[True,1]},{'boundary':[1.0,1]},{'boundary':[1]},{'coefficient':'Q'},{'extra':0}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**bad})
    def test_copy(self):
        p=fixture();r=receive_packet(p);r['input']['boundary'][0]=99;self.assertEqual(p,fixture())

if __name__=='__main__':unittest.main()
