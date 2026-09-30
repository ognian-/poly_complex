import unittest
from copy import deepcopy
from theory329_scroll import fixture,receive_packet,certificate

class Scroll(unittest.TestCase):
    def test_primitive(self):
        r=receive_packet(fixture());self.assertEqual(r['pairings'],['0','4'])
        self.assertEqual(r['gram_determinant'],12);self.assertFalse(r['full_exact_fibre_Hodge_exhaustion'])
    def test_reconstruct(self):
        for c in [['2/3','-5/7'],['0','1'],['-3','0']]:
            p=fixture();p['cycle_coefficients']=c;self.assertEqual(receive_packet(p)['cycle_coefficients'],c)
    def test_authority(self):
        for key,value in [('comparison_scope','full Hodge'),('coefficient','Z'),('equation_sha256','changed')]:
            p=fixture();p[key]=value
            with self.assertRaises(ValueError):receive_packet(p)
    def test_no_float(self):
        p=fixture();p['cycle_coefficients']=[0.0,1]
        with self.assertRaises(ValueError):receive_packet(p)
    def test_immutable(self):
        p=fixture();q=deepcopy(p);receive_packet(p);self.assertEqual(p,q)
    def test_normal(self):
        a=certificate()['surface'];self.assertEqual(6*a['H_squared']+3*a['K_H']+a['K_squared']-a['c2_TS'],7)

if __name__=='__main__':unittest.main()
