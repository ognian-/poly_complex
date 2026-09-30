import unittest,json
from copy import deepcopy
import sympy as s
from theory257_adjudication import ROOT
from theory331_geometry import fixture,receive_packet,effective_relation

class NativeGeometry(unittest.TestCase):
 def test_new_surface_old_span(self):
  r=receive_packet(fixture());self.assertEqual(r['actual_surface_degree'],6)
  self.assertFalse(r['new_independent_Hodge_direction']);self.assertEqual(r['projector_action'],['3','-1'])
 def test_gram_relation(self):
  G=s.Matrix(receive_packet(fixture())['gram']);v=s.Matrix([-3,1,1])
  self.assertEqual(G*v,s.zeros(3,1));self.assertEqual(G.rank(),2)
 def test_six_effective_divisors(self):
  loc={n:s.Symbol(n) for n in ['S','U','V','WqH0','WqH2','Z01','Z03','Z12','Z23','Z02']}
  # V is not a distinct scalar: it is the actual X intersect (x0,x1)=Z01.
  profile=next(r for r in json.loads((ROOT/'theory331-geometry-cas.json').read_text())['ideal_profiles'] if r['name']=='linear-section')
  self.assertIn('x0',profile['groebner_basis']);self.assertIn('x1',profile['groebner_basis'])
  loc['V']=loc['Z01']
  total=sum(s.sympify(r['divisor'],locals=loc) for r in effective_relation()['rational_functions'])
  self.assertEqual(s.expand(total),loc['S']+loc['U']-3*loc['Z02'])
 def test_Q_remainder(self):
  x=s.symbols('x0:6');loc=dict(zip(map(str,x),x));F=s.sympify(json.loads((ROOT/'theory329-scroll-receiver.json').read_text())['integral_cubic'].replace('^','**'),locals=loc)
  Q=s.sympify(json.loads((ROOT/'theory331-geometry-cas.json').read_text())['Q'].replace('^','**'),locals=loc)
  self.assertEqual(s.expand(F-F.subs(x[5],0)-x[5]*Q),0)
 def test_pencil_coordinate_nonzero(self):
  x=s.symbols('x0:6');loc=dict(zip(map(str,x),x));F=s.sympify(json.loads((ROOT/'theory329-scroll-receiver.json').read_text())['integral_cubic'].replace('^','**'),locals=loc)
  for carrier,coords in [(0,[2,3]),(2,[0,1,3])]:
   f=F.subs(x[carrier],0)
   for k in coords:self.assertNotEqual(s.expand(f.subs(x[k],0)),0)
 def test_erasing_exceptional_rejected(self):
  p=fixture();p['retain_exceptional_component']=False
  with self.assertRaises(ValueError):receive_packet(p)
 def test_pairing_only_rejected(self):
  p=fixture();p['target']='arbitrary Hodge class with two pairings'
  with self.assertRaises(ValueError):receive_packet(p)
 def test_coefficients_rejected(self):
  p=fixture();p['coefficient']='Q'
  with self.assertRaises(ValueError):receive_packet(p)
 def test_copy(self):
  p=fixture();r=receive_packet(p);r['actual_surface_ideal'][0]='0'
  self.assertNotEqual(receive_packet(p)['actual_surface_ideal'][0],'0')
 def test_retention_integer_is_not_bool(self):
  p=fixture();p['retain_exceptional_component']=1
  with self.assertRaises(ValueError):receive_packet(p)
 def test_tuple_minors_not_literal_list(self):
  p=fixture();p['minors']=tuple(p['minors'])
  with self.assertRaises(ValueError):receive_packet(p)

if __name__=='__main__':unittest.main()
