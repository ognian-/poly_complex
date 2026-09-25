import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory265_hodge import detector,produce_detector,local_charts,product_dual_complex,odd_graph_pilot,surface_packet

class SurfaceTests(unittest.TestCase):
    def test_charts(self):
        r=local_charts();self.assertEqual(r['new_divisorial_components'],0)
        self.assertEqual(r['central_multiplicities'],[1,1,1])
    def test_dual_complex(self):
        r=product_dual_complex();self.assertEqual(r['f_vector'],[36,160,128])
        self.assertEqual(r['boundary_ranks'],[35,119]);self.assertEqual(r['betti'],[1,6,9])
    def test_alternate_order(self):
        a=product_dual_complex();b=product_dual_complex([*range(6,36),*range(6)])
        self.assertNotEqual(a['diagonals'],b['diagonals']);self.assertEqual(a['betti'],b['betti'])
    def test_order_guards(self):
        for order in ([0]*36,list(range(35)),[False]+list(range(1,36))):
            with self.assertRaises(ValueError):product_dual_complex(order)
    def test_coinvariant_and_hostile(self):
        r=odd_graph_pilot();self.assertEqual(r['H2_monodromy_rank'],10)
        self.assertTrue(r['detector']['nonzero_coinvariant'])
        self.assertFalse(r['closed_nonzero_in_image_hostile']['detected'])
    def test_ramification_and_units(self):
        for e in (1,2,3):
            for k in (-3,0,2):
                r=odd_graph_pilot(e,k);self.assertEqual(r['detector']['nonzero_coinvariant'],k!=0)
                self.assertEqual(r['detector']['detected'][1],str(k))
    def test_bad_detector(self):
        with self.assertRaises(ValueError):detector([[0,1],[0,0]],[[1,0]],[1,0])
        for value in (0.5,True,'1/0'):
            with self.assertRaises(ValueError):detector([[0]],[[1]],[value])
    def test_zero_detector_inconclusive(self):
        r=detector([[0]],[[0]],[1]);self.assertFalse(r['nonzero_coinvariant'])
        self.assertIn('inconclusive',r['zero_means'])
    def test_complete_annihilator_producer(self):
        for matrix,vector,expected in (([[0,1],[0,0]],[1,0],False),
            ([[0,1],[0,0]],[0,1],True),([[1,0],[0,1]],[1,2],False),
            ([[0,0],[0,0]],[3,4],True)):
            p=produce_detector(matrix,vector)
            self.assertEqual(detector(**p)['nonzero_coinvariant'],expected)
    def test_exact_named_receiver(self):
        for c in (-2,2):
            r=surface_packet(central_t=c,unit_exponent=-2)
            self.assertEqual(r['boundary_push_coefficient'],-128)
            self.assertTrue(r['decomposable']);self.assertFalse(r['octic_join_constructed'])
        for kw in ({'central_t':True},{'unit_exponent':1.0},{'family':'unrelated'}):
            with self.assertRaises(ValueError):surface_packet(**kw)

if __name__=='__main__':unittest.main()
