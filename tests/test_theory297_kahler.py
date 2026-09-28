import unittest
import sympy as s

class MomentTests(unittest.TestCase):
    def test_parseval_bistochastic_moment_defect(self):
        X=s.Matrix([[0,1],[1,0]]);Z=s.diag(1,-1);a=s.diag(1,0)
        cs=[s.Rational(3,5)*X,s.Rational(4,5)*Z]
        S=sum((c*c.T for c in cs),s.zeros(2));K=sum((c.T*c for c in cs),s.zeros(2))
        self.assertEqual(S,s.eye(2));self.assertEqual(K,s.eye(2))
        new=sum(((c*a)*(c*a).T-(c*a).T*(c*a) for c in cs),s.zeros(2))
        self.assertEqual(new,s.diag(s.Rational(-9,25),s.Rational(9,25)))
        self.assertEqual(s.trace(new),0)
        phi=sum((c*a*a.T*c.T for c in cs),s.zeros(2))
        self.assertEqual(new-(a*a.T-a.T*a),phi-a*a.T-a.T*(K-s.eye(2))*a)
    def test_scalar_safe_case(self):
        a=s.Matrix([[1,2],[3,4]])
        cs=[s.Rational(3,5)*s.eye(2),s.Rational(4,5)*s.eye(2)]
        new=sum(((c*a)*(c*a).T-(c*a).T*(c*a) for c in cs),s.zeros(2))
        self.assertEqual(new,a*a.T-a.T*a)

if __name__=='__main__':unittest.main()
