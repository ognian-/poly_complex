from pathlib import Path
import sys,unittest
from copy import deepcopy
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory320_joint as m

class Joint(unittest.TestCase):
 def test_classes(self):
  for t in range(-5,8):
   r=m.receive_packet({**m.fixture(),'parameter':str(t)})
   self.assertEqual(r['cycle_constructed'],t!=4)
   if t!=4:self.assertEqual(r['Chow_c2_coefficients'],[2,0,0,0,0,0])
 def test_multiplicity(self):
  r=m.receive_packet(m.fixture());self.assertEqual(r['moving_divisor_geometric_multiplicities'],[4])
  self.assertNotEqual(r['reduced_support_hostile_coefficients'],r['Chow_Z_coefficients'])
  self.assertEqual(m.receive_packet({**m.fixture(),'parameter':'1'})['moving_divisor_geometric_multiplicities'],[2,2])
 def test_domain_separator(self):
  r=m.receive_packet(m.fixture());self.assertTrue(r['cycle_constructed']);self.assertFalse(r['response_L2_primitive']);self.assertTrue(r['response_determinant_class'])
  vals=[m.truncated_norm(Q(1,2**n),1) for n in range(1,10)];self.assertTrue(all(a<b for a,b in zip(vals,vals[1:])))
 def test_actual_degrees(self):
  for a,b in zip(m.A,m.B):self.assertEqual(a+b,6)
  self.assertEqual(m.coefficients(m.A,m.B),[20,18,18,18,18,18])
 def test_hard_guards(self):
  for k,v in [('parameter','0.0'),('parameter',True),('coefficient','F2'),('retain_multiplicity',False),('trace','counting'),('plus_degrees',[4,2,3,True])]:
   with self.assertRaises(ValueError):m.receive_packet({**m.fixture(),k:v})
  with self.assertRaises(ValueError):m.receive_packet({**m.fixture(),'claimed_theorem':True})
 def test_isolation(self):
  p=m.fixture();q=deepcopy(p);r=m.receive_packet(p);r['input']['plus_degrees'][0]=99;self.assertEqual(p,q)

if __name__=='__main__':unittest.main()
