import unittest
from copy import deepcopy
from fractions import Fraction as F
from theory328_compiler import *


class CompilerTests(unittest.TestCase):
    def test_full_comparison(self):
        b, inv, det, cs = comparison()
        self.assertEqual((len(planes()),len(b)),(405,21))
        self.assertNotEqual(det,0)
        self.assertEqual(len(cs),405)
        self.assertEqual(set(intersection_dimension(0,j) for j in range(405)),{0,1,2,3})
    def test_actual_primitive_cycle(self):
        c=receive_packet(fixture())
        self.assertEqual((c['degree_h2'],c['square']),('0','24'))
        self.assertFalse(c['singular_bounding_chain_constructed'])
    def test_signed_quadric(self):
        self.assertEqual(receive_packet(fixture('quadric'))['primitive_eta'],'1')
    def test_hostile_positive(self):
        for mode in ('quadric','cubic'):
            p=fixture(mode);p['allow_signed']=False
            with self.assertRaises(ValueError):receive_packet(p)
    def test_short_observer_panel(self):
        with self.assertRaises(ValueError):reconstruct([3,1])
    def test_unbound_and_erased(self):
        for key,value in [('target_authority','numeric agreement'),('coefficient','Z'),('comparison','two-observer-panel')]:
            p=fixture();p[key]=value
            with self.assertRaises(ValueError):receive_packet(p)
    def test_multiplicity_matters(self):
        p=fixture();p['cycle']=[[0,'1'],[1,'-1'],[2,'-1']]
        self.assertEqual(receive_packet(p)['degree_h2'],'-1')
    def test_same_hilbert_poly_separator(self):
        self.assertNotEqual(gram()[0],gram()[1])


if __name__=='__main__':unittest.main()
