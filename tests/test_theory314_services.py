import unittest
from copy import deepcopy
from theory314_services import boundary_family,boundary_minimum,quotient,hom

class Services314(unittest.TestCase):
 def test_actual_integer_family_consumed(self):
  v={'coefficient':'Z','receiver':'coupled-three-state-integral-pencil','boundary':7}
  p=boundary_family(v);out=boundary_minimum(p)
  self.assertEqual(out['status'],'constructed')
  bad=deepcopy(p);bad['family']['period']=True
  with self.assertRaises(ValueError):boundary_minimum(bad)
  with self.assertRaises(ValueError):boundary_family({**v,'boundary':True})
  with self.assertRaises(ValueError):boundary_family({**v,'boundary':1.0})
 def test_quotient_separator_not_positive(self):
  v={'coefficient':'Q','receiver':'A2-mu2-Kahler-weight2','coefficients':[0,-1,1,0]}
  self.assertFalse(quotient(v)['Kahler_realizable'])
  self.assertTrue(quotient({**v,'coefficients':[1,2,2,3]})['Kahler_realizable'])
 def test_obstruction_is_not_a_comparison(self):
  x=hom({'coefficient':'Q','receiver':'named-nonminimal-Hom-arity-five','case':'transferred-source'})
  self.assertFalse(x['selected_five_jet_solvable'])

if __name__=='__main__':unittest.main()
