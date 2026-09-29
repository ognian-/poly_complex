import unittest
from copy import deepcopy
from fractions import Fraction as Q
from theory320_metric import fixture,receive_packet
class Metric(unittest.TestCase):
 def test_pair(self):
  for point in (['145/144','17/144','9/8'],['145/144','-17/144','8/9']):
   r=receive_packet({**fixture(),'point':point});self.assertTrue(r['zero_energy']);self.assertTrue(r['regular_geometric_solution']);self.assertEqual(r['positive_s_zero_count'],2)
 def test_negative(self):
  r=receive_packet({**fixture(),'delta':'-1/64','point':['1','0','1']});self.assertEqual(r['positive_s_zero_count'],0);self.assertGreater(Q(r['energy']),0)
 def test_collision(self):
  r=receive_packet({**fixture(),'delta':'0','point':['1','0','1']});self.assertEqual(r['Jacobian_determinant'],'0');self.assertEqual(r['positive_s_zero_count'],1)
 def test_zero_weight(self):self.assertIsNone(receive_packet({**fixture(),'epsilon':'0'})['positive_s_zero_count'])
 def test_box_grid(self):
  for i in range(-2,3):
   for j in range(-2,3):
    for k in range(-2,3):
     r=receive_packet({**fixture(),'point':[str(1+Q(i,16)),str(Q(j,16)),str(1+Q(k,16))]});self.assertGreaterEqual(Q(r['bound_slack']),0)
 def test_guards(self):
  for change in ({'delta':'1'},{'coefficient':'C'},{'epsilon':True},{'extra':0}):
   with self.assertRaises(ValueError):receive_packet({**fixture(),**change})
