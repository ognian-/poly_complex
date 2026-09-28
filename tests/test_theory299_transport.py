import unittest
import sympy as S
from theory299_transport import triangle,glue,schur,recover_triangle,pauli_family,commutant_dimension,report

class TransportTests(unittest.TestCase):
    def test_symbolic(self): self.assertTrue(report()['staged_equals_joint'])
    def test_recovery(self):
        for p in [S.Rational(-2),S.Rational(1,3),S.Rational(7,2)]:
            self.assertEqual(recover_triangle(triangle(p,S.Rational(3,4))),(p,S.Rational(3,4)))
    def test_constant_kernel(self):
        L=glue(2,S.Rational(1,2),-1,3)
        self.assertEqual(L*S.ones(4,1),S.zeros(4,1));self.assertEqual(L.rank(),3)
    def test_height_guard(self):
        for h in [0,-1]:
            with self.assertRaises(ValueError):triangle(0,h)
    def test_real_guard(self):
        for p in [S.I,0.5,S.oo]:
            with self.assertRaises(ValueError):triangle(p,1)
    def test_receiver_guard(self):
        with self.assertRaises(ValueError):recover_triangle(S.eye(3))
    def test_gauge_jump(self):
        self.assertEqual([commutant_dimension(pauli_family(t)) for t in [0,S.Rational(1,2),1]],[2,1,2])

if __name__=='__main__': unittest.main()
