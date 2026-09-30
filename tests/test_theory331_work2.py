import unittest
import sympy as s
from theory331_work2 import fixture,receive_packet,polynomial

class NativeWork2(unittest.TestCase):
 def test_chain_change(self):
  r=receive_packet(fixture());P=s.Matrix(r['chain_basis_change']);Pi=s.Matrix(r['inverse_chain_basis_change'])
  self.assertEqual(P*Pi,s.eye(2));self.assertEqual(P.det(),1)
 def test_derived_geometry(self):
  r=receive_packet(fixture());self.assertEqual(r['Tor1'],'S/(z-1)*v');self.assertEqual(r['geometric_H2'],'0')
 def test_actual_filling(self):
  r=receive_packet(fixture('cycle-filling'))['native_filling'];self.assertTrue(r['cycle_is_boundary']);self.assertEqual(r['absolute_filling_emitted'],[[0,1],[1,1]])
 def test_augmented_obstruction(self):
  p=fixture('cycle-filling');p['cycle_polynomial']=[[0,1]]
  r=receive_packet(p)['native_filling'];self.assertFalse(r['cycle_is_boundary']);self.assertIsNone(r['absolute_filling_emitted'])
 def test_negative_powers(self):
  p=fixture('cycle-filling');p['cycle_polynomial']=[[-3,2],[-1,-2]]
  r=receive_packet(p)['native_filling'];self.assertTrue(r['cycle_is_boundary'])
  z=s.Symbol('z');self.assertEqual(s.expand((z-1)*polynomial(r['absolute_filling_emitted'])-polynomial(p['cycle_polynomial'])),0)
 def test_many_integral_cycles(self):
  for k in range(-6,7):
   if not k:continue
   p=fixture('cycle-filling');p['cycle_polynomial']=sorted([[k,3],[0,-2]])
   r=receive_packet(p)['native_filling'];self.assertEqual(r['homology_coordinate'],1)
 def test_cup(self):
  r=receive_packet(fixture('cup-intersection'))['native_cup'];self.assertEqual(r['oriented_intersection_determinant'],1)
  self.assertIn('exact',r['pullback_a_prime'])
 def test_coefficient(self):
  p=fixture();p['coefficient']='Q[z^+-1]'
  with self.assertRaises(ValueError):receive_packet(p)
 def test_orientation(self):
  p=fixture();p['orientation']='unsigned'
  with self.assertRaises(ValueError):receive_packet(p)
 def test_missing_complex(self):
  p=fixture();p['retain_full_presented_complex']=False
  with self.assertRaises(ValueError):receive_packet(p)
 def test_bool(self):
  p=fixture('cycle-filling');p['cycle_polynomial']=[[True,1]]
  with self.assertRaises(ValueError):receive_packet(p)
 def test_copy(self):
  p=fixture();r=receive_packet(p);r['chain_basis_change'][0][0]=99
  self.assertEqual(receive_packet(p)['chain_basis_change'][0][0],1)
 def test_output_bound_is_not_input_bound(self):
  p=fixture('cycle-filling');p['cycle_polynomial']=[[0,-1000],[1,-1000],[2,1000],[3,1000]]
  r=receive_packet(p)['native_filling'];self.assertTrue(r['cycle_is_boundary'])
  self.assertEqual(r['absolute_filling_emitted'],[[0,1000],[1,2000],[2,1000]])
 def test_fixed_literal_bool_lookalikes(self):
  for field,value in [('deck_map',[True,1]),('retain_full_presented_complex',1)]:
   p=fixture();p[field]=value
   with self.assertRaises(ValueError):receive_packet(p)
 def test_tuple_not_literal_list(self):
  p=fixture();p['deck_map']=(1,1)
  with self.assertRaises(ValueError):receive_packet(p)

if __name__=='__main__':unittest.main()
