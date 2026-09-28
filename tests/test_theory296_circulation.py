import unittest
import sympy as s
from theory296_circulation import unit_cancel

class IntegralCancellationTests(unittest.TestCase):
    def test_signed_pivots(self):
        for a in (-1,1):
            x=unit_cancel([[a,2,3],[3,4,5],[6,7,8]])
            self.assertEqual(x['T'].det(),1);self.assertEqual(x['R'].det(),1)
    def test_torsion_rejected(self):
        with self.assertRaises(ValueError):unit_cancel([[2,0],[0,1]])
    def test_fraction_rejected(self):
        with self.assertRaises(ValueError):unit_cancel([[1,s.Rational(1,2)],[0,1]])
    def test_neighbor_relations(self):
        D=s.Matrix([[1,2,3],[2,4,6]]);x=unit_cancel(D)
        Q=s.Matrix.hstack(*D.nullspace());P=s.Matrix.vstack(*[v.T for v in D.T.nullspace()])
        self.assertEqual((x['T'].inv()*Q)[0,:],s.zeros(1,Q.cols))
        self.assertEqual((P*x['R'].inv())[:,0],s.zeros(P.rows,1))
if __name__=='__main__':unittest.main()
