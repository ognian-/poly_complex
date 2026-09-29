import unittest
from fractions import Fraction as Q
from theory326_tropical import *
class TropicalTests(unittest.TestCase):
 def test_commuting_double_exterior(self):
  M=MomentModule();x={(0,0):1};y={(1,1):1};b={((),(2,)):Q(1)}
  self.assertEqual(M.D(x,M.D(y,b)),M.D(y,M.D(x,b)))
  self.assertEqual(M.D(x,M.D(y,b)),{((0,1),(0,1,2)):1})
 def test_nilpotent_all_basis(self):
  for m in range(1,5):
   for p in range(1,m+1):
    M=MomentModule(m,p);x={(i%2,i):Q(i+1) for i in range(m)}
    for b in M.basis:
     v={b:Q(1)}
     self.assertEqual(M.F(x,M.Finv(x,v)),v)
     self.assertEqual(add(M.exp(x,v),scale(v,-1)),M.D(x,M.F(x,v)))
 def test_endpoint_higher_obstruction(self):self.assertFalse(endpoint_hostile()['incident_segment_boundary'])
 def test_moment_pilot_dimensions(self):
  p=moment_pilot();self.assertEqual(p['module_grades'],[3,6,1]);self.assertEqual(p['augmentation_image_and_kernel_dimensions'],[[3,3],[3,3],[0,0],[0,0]])
 def test_wrong_eigenwave_rejected(self):
  M=MomentModule();self.assertRaises(ValueError,M.lift,[{(0,0):1}],{(0,):{((),(1,)):Q(1)}})
 def test_theta_marked_class(self):self.assertTrue(theta_cycle()['full_marked_coordinates_verified'])
 def test_theta_product(self):self.assertEqual(theta_cycle(True)['cycle_dimension'],2)
 def test_coefficients_not_real_multiplication(self):
  M=MomentModule();v={((),(2,)):Q(1)};x={(0,0):1,(1,1):1}
  self.assertEqual(M.D(x,M.D(x,v)),{((0,1),(0,1,2)):2})
 def test_cycle_not_algebraic_lift(self):self.assertFalse(theta_cycle()['algebraic_cycle_lift'])
 def test_strict_receiver(self):
  for p in [{'mode':'theta-cycle','algebraic':True},{'mode':'unknown'},[]]:self.assertRaises(ValueError,receive_packet,p)
if __name__=='__main__':unittest.main()
