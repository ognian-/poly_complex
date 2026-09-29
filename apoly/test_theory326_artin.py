import unittest
from theory326_artin import *
class ArtinTests(unittest.TestCase):
 def test_nonzero_growing_groups(self):
  r=tower();self.assertEqual([x['old_dimension'] for x in r['groups']],[4,8,4]);self.assertEqual([x['new_dimension'] for x in r['groups']],[16,32,16])
 def test_pullback_not_trace(self):
  r=tower();self.assertEqual([x['pullback_rank'] for x in r['groups']],[4,0,0]);self.assertEqual([x['trace_rank'] for x in r['groups']],[0,0,4])
 def test_dual_variance(self):
  for b in range(3):
   r=tower(b=b,n=0)
   for j in range(2*b+1):self.assertEqual(r['groups'][j]['pullback_rank'],r['groups'][2*b-j]['trace_rank'])
 def test_component_coverage(self):self.assertEqual(sorted(tower()['component_map']),[0]*4+[1]*4+[2]*4+[3]*4)
 def test_skyscraper_is_not_zero(self):self.assertEqual(tower(b=0,n=0)['groups'][0]['pullback_rank'],1)
 def test_wrong_characteristic_rejected(self):self.assertRaises(ValueError,tower,ell=4)
 def test_native_debt(self):self.assertFalse(tower()['native_unbounded_condensed_comparison'])
 def test_strict_packet(self):self.assertRaises(ValueError,receive_packet,{'variance':'trace'})
if __name__=='__main__':unittest.main()
