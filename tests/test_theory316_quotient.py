import unittest
from theory316_quotient import receive_packet,fixture,certificate

class Quotient(unittest.TestCase):
 def test_primitive(self):self.assertEqual(receive_packet(fixture())['primitive'],'x**4 + x**2*y**2 + y**4')
 def test_nonclosed_not_nonrealizable(self):
  r=certificate()['nonclosed_but_Kahler_image']['analysis']
  self.assertIn('not decided',r['quotient_Kahler_realization'])
 def test_wrong_invariant(self):
  p=fixture();p['form']=[[[0,0,'1']],[]]
  with self.assertRaises(ValueError):receive_packet(p)
 def test_log_rejection(self):
  p=fixture();p['form']=[[[-1,0,'1']],[]]
  with self.assertRaises(ValueError):receive_packet(p)
 def test_zero(self):
  p=fixture();p['form']=[[],[]];self.assertTrue(receive_packet(p)['closed'])

if __name__=='__main__':unittest.main()
