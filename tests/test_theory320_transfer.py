import unittest
from theory320_transfer import *
class Transfer(unittest.TestCase):
 def test_certificate(self):self.assertTrue(certificate()['relative_restriction_fixed'])
 def test_square(self):self.assertTrue(all(not diff(x) for x in D))
 def test_odd(self):self.assertEqual(mul(k,k),{});self.assertEqual(mul(k,B0),scale(mul(B0,k),-1))
 def test_leibniz(self):
  for i in range(len(NAMES)):
   for j in range(len(NAMES)):
    self.assertEqual(diff(mul(gen(i),gen(j))),add(mul(D[i],gen(j)),scale(mul(gen(i),D[j]),(-1)**DEG[i])))
 def test_scope(self):self.assertFalse(receive_packet(fixture())['actual_geometric_primitives_computed'])
 def test_guards(self):
  for v in ({'coefficient':'Q'},{'metrics_trivial_near_D':False},{'dt_filtration':True},{'extra':0}):
   with self.assertRaises(ValueError):receive_packet({**fixture(),**v})
