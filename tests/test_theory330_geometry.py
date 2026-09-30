import unittest
from copy import deepcopy
from theory330_geometry import *

class Geometry(unittest.TestCase):
    def test_chow_composition(self):
        self.assertEqual(mul(mul(C,G),C),C)
        self.assertEqual(mul(C,G),((Q(1),Q(0)),(Q(0),Q(1))))
        for a,b in [(0,0),(3,-7),(Q(1,5),Q(-2,3))]:
            p=fixture();p['cycle_coefficients']=[str(a),str(b)]
            self.assertEqual(receive_packet(p)['cycle_action'],[str(a),str(b)])
    def test_product_ideals(self):
        ps=product_cycles();self.assertEqual(len(ps),4)
        self.assertTrue(all(p['ambient']==['F_x','F_y'] for p in ps))
        self.assertIn('y5',ps[3]['right_ideal'])
    def test_chambers(self):
        for a in range(10):
            for b in range(10):
                s=sections(a,b);self.assertEqual(s['h0'],sum(max(b-j+1,0) for j in range(a+1)))
                self.assertEqual(s['fixed_e'],max(a-b,0))
        self.assertEqual(sections(1,2)['h0'],5)
        self.assertEqual(sections(4,0)['h0'],1)
        self.assertEqual(sections(-1,2)['h0'],0)
    def test_hostile(self):
        for key,value in [('coefficient','Z'),('target','any rational Hodge class'),('equation_sha256','0'*64)]:
            p=fixture();p[key]=value
            with self.assertRaises(ValueError):receive_packet(p)
        p=fixture('sections');p['Picard_coordinates']=[1.5,2]
        with self.assertRaises(ValueError):receive_packet(p)
    def test_pde_boundaries(self):
        r=receive_packet(fixture('PDE'))
        self.assertEqual(r['distinguished_root'],'-2')
        self.assertFalse(r['finite_prefix_authorizes_root'])
        p=fixture('PDE');p['ideal']='scroll minors'
        with self.assertRaises(ValueError):receive_packet(p)
if __name__=='__main__':unittest.main()
