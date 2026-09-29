import unittest
from theory316_hom import fixture,receive_packet,certificate,inverse
from theory315_hom import dilation_formula

class HigherHom(unittest.TestCase):
 def test_relative(self):self.assertTrue(receive_packet(fixture())['all_lower_choices_retained'])
 def test_lower_choices(self):self.assertTrue(certificate()['lower_choice_relative'])
 def test_quasi_iso_not_inverse(self):
  with self.assertRaises(ValueError):inverse(dilation_formula(2,0,4),4)
 def test_omitted_lower(self):
  p=fixture();del p['first']['2']
  with self.assertRaises(ValueError):receive_packet(p)
 def test_coefficient(self):
  p=fixture();p['coefficient']='R'
  with self.assertRaises(ValueError):receive_packet(p)

if __name__=='__main__':unittest.main()
