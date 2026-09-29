import unittest
import sympy as sp
from theory316_rdic import fold,repair,spectrum,mellin,serial,fixtures,certificate

class RDIC(unittest.TestCase):
 def test_certificate(self):self.assertTrue(certificate()['quadratic_expansion_checked'])
 def test_sign_automorphism(self):
  I,g=fixtures();r=fold({'coefficient':'R','receiver':'real-octonion-componentwise-fold','blocks':[serial(g)]})
  self.assertTrue(r['positive_multiplicative_fold'])
 def test_zero_is_not_unital(self):
  r=fold({'coefficient':'R','receiver':'real-octonion-componentwise-fold','blocks':[serial(sp.zeros(8))]})
  self.assertTrue(r['multiplicative']);self.assertFalse(r['positive_multiplicative_fold'])
 def test_bad_anchor_and_far(self):
  I,_=fixtures()
  for T,g in [(I,sp.zeros(8)),(2*I,I)]:
   with self.assertRaises(ValueError):repair({'coefficient':'R','receiver':'local-real-octonion-repair','matrix':serial(T),'anchor':serial(g)})
 def test_coefficient_and_syntax(self):
  I,_=fixtures();p={'coefficient':'C','receiver':'real-octonion-componentwise-fold','blocks':[serial(I)]}
  with self.assertRaises(ValueError):fold(p)
  p['coefficient']='R';p['blocks'][0][0][0]='1e100000'
  with self.assertRaises(ValueError):fold(p)
 def test_spectrum(self):
  r=spectrum({'coefficient':'C','receiver':'central-weighted-real-law-spectrum','trace_parameter':'2/3'})
  self.assertEqual(r['kernel_trace'],'28/3');self.assertEqual(r['spectral_gap'],0)
 def test_Mellin_consumer(self):
  r=spectrum({'coefficient':'C','receiver':'central-weighted-real-law-spectrum','trace_parameter':'2/3'})
  self.assertTrue(mellin(r)['kernel_removed_before_Mellin'])
  r['spectral_gap']=8
  with self.assertRaises(ValueError):mellin(r)

if __name__=='__main__':unittest.main()
