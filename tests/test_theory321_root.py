import unittest
from copy import deepcopy
from fractions import Fraction as Q
import theory321_joint as j
import theory321_atomic as a
import theory321_metric as m

class RootReceivers(unittest.TestCase):
 def test_flat(self):
  r=j.receive_packet(j.fixture());self.assertEqual(r['Chow_coefficients'],[20,18,18,18,18,18]);self.assertEqual(len(r['chart_patterns']),27)
 def test_flat_controls(self):
  for k,v in [('parameter','0'),('saturate_parameter',False),('retain_all_components',False)]:
   with self.assertRaises(ValueError):j.receive_packet({**j.fixture(),k:v})
 def test_atomic(self):
  for r in range(2,13):
   for k in range(1,r+1):
    x=a.receive_packet({**a.fixture(),'rank':r,'power':k});self.assertEqual(x['cohomology_dimensions'],[str(Q(k,3))]*2)
 def test_Jacobian(self):
  x=a.receive_packet({**a.fixture(),'operation':'jacobian','power':3});self.assertEqual(x['spectral_measure'],[[0,'1'],[16,'1/3']])
 def test_atomic_controls(self):
  for k,v in [('rank',True),('atom_weight','0'),('atomic_trace','normalized'),('retain_operator',False),('operation','jacobian')]:
   with self.assertRaises(ValueError):a.receive_packet({**a.fixture(),k:v})
 def test_metric(self):
  x=m.receive_packet(m.fixture());self.assertEqual(x['delta'],'289/10368');self.assertFalse(x['exchange_isometric_at_point'])
 def test_collision(self):
  x=m.receive_packet({**m.fixture(),'s':'1'});self.assertIsNone(x['metric_delta']);self.assertEqual(x['limit_delta_metric'],'7/8')
 def test_metric_controls(self):
  for k,v in [('epsilon','0'),('retain_branch',False),('s','0'),('metric',[['1','0','0'],['0','0','0'],['0','0','1']])]:
   with self.assertRaises(ValueError):m.receive_packet({**m.fixture(),k:v})

if __name__=='__main__':unittest.main()
