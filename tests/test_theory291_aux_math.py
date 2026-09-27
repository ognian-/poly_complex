import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import sympy as s
import theory291_mellin as m
import theory291_spectral as z

class NewAuxMath(unittest.TestCase):
 def test_simple_pole(self):
  for n in range(3):
   self.assertEqual(s.simplify(m.residue_polynomial(2,1,s.Rational(1,2),n)
       -(-1)**(n+1)*s.gamma(s.Rational(1,2)+n)**2/s.factorial(n)),0)
 def test_double_pole(self):
  b=s.Rational(3,2)
  self.assertEqual(s.simplify(m.residue_polynomial(1,2,b,0)
    -s.gamma(b)*(s.polygamma(0,b)+2*s.EulerGamma-m.ELL)),0)
 def test_lazy_second_frame(self):
  V=s.Matrix([[3,4],[-4,3]])/5
  out=z.recover(z.sample_oracle((2,-1,2),s.Rational(5,3),1,s.diag(s.I,1)*V),3,20)
  self.assertEqual(out['word'],[2,-1,2]);self.assertLessEqual(out['acquired_addresses'],20)
 def test_budget_has_no_lookahead(self):
  seen=[]
  def f(v):seen.append(v);return z.sample_oracle((1,2),s.Integer(1),s.I,s.eye(2))(v)
  out=z.recover(f,2,1)
  self.assertEqual(out['status'],'budget-stop');self.assertEqual(seen,[()])
 def test_invalid_radius(self):
  with self.assertRaises(ValueError):z.recover(lambda v:s.eye(2),True,2)
 def test_paid_cache_write_stop_keeps_construction_count(self):
  import json
  import theory291_ac as ac
  rows=json.loads((Path(__file__).resolve().parents[1]/'theory291-ac-design.json').read_text())['cases']
  source=tuple(tuple(w) for w in rows[1]['source'])
  out=ac.run(source,8192,True)
  self.assertEqual(out['budget_stop']['phase'],'cache_write')
  self.assertEqual(out['native_successor_materializations'],out['events_by_phase']['preparation_native'])
  self.assertEqual(out['native_successor_materializations'],out['completed_uncached_successors']+1)
if __name__=='__main__':unittest.main()
