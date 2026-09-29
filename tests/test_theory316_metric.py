import unittest
from theory316_metric import transport,schur,fixture,certificate

class Metric(unittest.TestCase):
 def test_transport(self):
  r=transport(fixture());self.assertEqual(r['period'],5)
 def test_schur_correction(self):
  r=schur({'coefficient':'Z','receiver':'native-first-coordinate-integral-Schur','retained':[1,0]})
  self.assertEqual(r['integer_energy'],20);self.assertEqual(r['arithmetic_correction'],'16/3')
 def test_all_congruences(self):self.assertEqual(certificate()['Schur_congruence_index'],3)
 def test_nonsaturated(self):
  p=fixture();p['basis']=[[2,0,0],[0,1,0],[0,0,1]]
  with self.assertRaises(ValueError):transport(p)
 def test_wrong_coefficient_and_bool(self):
  p=fixture();p['coefficient']='Q'
  with self.assertRaises(ValueError):transport(p)
  p=fixture();p['boundary']=True
  with self.assertRaises(ValueError):transport(p)
 def test_early_size_guard(self):
  p=fixture();p['covector'][0]=1<<10000
  with self.assertRaises(ValueError):transport(p)

if __name__=='__main__':unittest.main()
