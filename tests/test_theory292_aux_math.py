import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import sympy as s
import theory292_mellin as m
import theory292_spectral as z
import theory292_ac as ac

class Auxiliary292(unittest.TestCase):
 def test_slope_simple_pole(self):
  for n in range(3):
   a,beta,b=s.Integer(2),s.Rational(1,2),s.Rational(3,2)
   expected=(-1)**(n+1)*s.gamma(a*(b+n)/beta)**2/(s.factorial(n)*beta)
   self.assertEqual(s.simplify(m.pole_jet(2,1,a,beta,b,n)-expected),0)
 def test_slope_double_jet(self):
  a,beta,b=s.Rational(1,2),s.Integer(2),s.Integer(1)
  expected=s.gamma(a*b/beta)**2/beta**2*(2*a*s.polygamma(0,a*b/beta)+2*beta*s.EulerGamma-m.ELL)
  self.assertEqual(s.simplify(m.pole_jet(2,2,a,beta,b,0)-expected),0)
 def test_scaled_sector_not_unscaled(self):
  x={**m.example(),'left_slope':'1/2','right_slope':'1/2','log_imag_pi':'1'}
  with self.assertRaises(ValueError):m.unequal_slope(x)
 def test_noisy_rotated_projection(self):
  V=s.Matrix([[3,4],[-4,3]])/5;P=V.T*s.diag(0,1)*V;c=s.Rational(3,2)
  f=z.sample_oracle((2,-1,2),c,s.I,V)
  def noisy(v):return f(v)+V.T*s.Matrix([[0,c/5],[0,0]])*V
  out=z.recover_noisy(noisy,3,19,c,P,c/5)
  self.assertEqual(out['word'],[2,-1,2]);self.assertLessEqual(out['attempted_addresses'],19)
 def test_noise_boundary_rejects(self):
  with self.assertRaises(ValueError):z.recover_noisy(lambda v:s.eye(2),2,4,1,s.diag(0,1),s.Rational(1,2))
 def test_failed_callback_paid(self):
  def bad(v):raise RuntimeError('source failed')
  out=z.recover_noisy(bad,2,1,1,s.diag(0,1),0)
  self.assertEqual(out['status'],'invalid-response');self.assertEqual(out['attempted_addresses'],1)
 def test_inexact_callback_rejected_and_paid(self):
  out=z.recover_noisy(lambda v:s.Matrix([[0,0],[0,s.Float(1)]]),2,1,1,s.diag(0,1),0)
  self.assertEqual(out['status'],'invalid-response');self.assertEqual(out['attempted_addresses'],1)
 def test_inexact_reference_rejected(self):
  with self.assertRaises(ValueError):z.recover_noisy(lambda v:s.eye(2),2,1,1,s.diag(0,s.Float(1)),0)
 def test_dag_all_moves(self):
  src=((1,2,-1),(2,1));d=ac.WordDAG(ac.p.Meter(100000));ids=tuple(d.encode(w) for w in src)
  for move in range(14):self.assertEqual(d.decode(d.move(ids,move)),ac.p.ac.apply(src,move,ac.p.ac.ORDINARY))
 def test_dag_reduction_is_id(self):
  d=ac.WordDAG(ac.p.Meter(10000));a=d.encode((1,2));self.assertEqual(d.encode((1,2,1,-1)),a)
 def test_dag_zero_budget(self):
  out=ac.run(((1,),(2,)),0);self.assertEqual(out['status'],'total_budget_stop');self.assertIsNone(out['certificate'])
if __name__=='__main__':unittest.main()
