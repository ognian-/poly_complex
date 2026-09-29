import unittest
from sage.all import QQ,PolynomialRing,matrix,identity_matrix
class JointAlgebra(unittest.TestCase):
 def test_actual_finite_flat_equations(self):
  R=PolynomialRing(QQ,'t');t=R.gen();I=identity_matrix(R,4)
  X=matrix(R,[[0,t,0,0],[1,0,0,0],[0,0,0,t],[0,0,1,0]])
  Y=matrix(R,[[0,0,0,t*(t-1)],[0,0,t-1,0],[1,0,0,0],[0,1,0,0]])
  self.assertEqual(X*X,t*I);self.assertEqual(X*Y,Y*X);self.assertEqual(Y*Y,X**3-X)
  Z=Y.apply_map(lambda v:v(0));self.assertEqual(Z**4,0);self.assertNotEqual(Z**3,0)
 def test_collision_jacobian_and_ramification(self):
  R=PolynomialRing(QQ,names=('u','r'));u,r=R.gens();self.assertEqual((u**4).derivative(u),4*u**3)
  self.assertEqual((u**4-r**4).subs(u=r),0)
