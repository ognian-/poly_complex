import unittest
import sympy as s
from theory303_metric import optimal_equal_stiffness
from theory302_metric import small_probe_separator
class Metric(unittest.TestCase):
 def test_optimum_all_small_m(self):
  e=s.symbols('e',positive=True)
  for m in range(2,15):
   p=optimal_equal_stiffness(m,s.Rational(3,2));f=s.Rational(3,2)*e/((1+(m-1)*e)*(1+m*e))
   self.assertEqual(s.simplify(f.subs(e,p['epsilon'])-p['minimal_gap']),0)
   self.assertEqual(s.simplify(s.diff(f,e).subs(e,p['epsilon'])),0)
 def test_last_gap(self):
  for m in range(2,12):
   for e in (s.Rational(1,100),s.Rational(1,3),s.Integer(3)):
    poles=[1/(1+i*e) for i in range(1,m+1)]
    self.assertEqual(min(poles[i]-poles[j] for i in range(m) for j in range(i+1,m)),e/((1+(m-1)*e)*(1+m*e)))
 def test_uniform_bound_kernel(self):
  t,e,c=s.symbols('t e c',nonnegative=True)
  self.assertEqual(s.expand((1+t)**2-4*t),s.expand((t-1)**2))
  self.assertEqual(s.factor((1+t)*(1+t+e*c*t)-(1+t)**2),c*e*t*(t+1))
  self.assertEqual(small_probe_separator()['bound'],s.Rational(199,196))
 def test_guards(self):
  for m in (True,1,2.0):
   with self.assertRaises(ValueError):optimal_equal_stiffness(m)
  with self.assertRaises(ValueError):optimal_equal_stiffness(2,0)
