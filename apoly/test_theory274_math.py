import unittest
from fractions import Fraction
from theory274_math import spectral_moment,logdet,exact_checks

class MathChecks(unittest.TestCase):
    def test_positive_rational_moments(self):
        self.assertEqual(spectral_moment([1,2],2),Fraction(1,6))
        self.assertEqual(spectral_moment([Fraction(1,2)]*3,0),1)
    def test_determinant_not_betti(self):
        self.assertNotEqual(logdet([1]),logdet([2]))
        self.assertEqual(logdet([1,1]),-2)
    def test_guards(self):
        for rates,n in (([],0),([0],0),([-1],0),([1.0],0),([True],0),([1],True),([1],-1)):
            with self.assertRaises(ValueError):spectral_moment(rates,n)
    def test_exact_symbolic_controls(self):
        r=exact_checks();self.assertEqual(r['exact_moment_checks'],84)
        self.assertEqual(len(r['finite_moment_hostiles']),5)

if __name__=='__main__':unittest.main()
