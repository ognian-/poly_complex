import unittest
from fractions import Fraction as Q
from theory327_tropical import *

class NativeTropical(unittest.TestCase):
    def test_native_not_straight(self):
        r=filling_pilot();self.assertEqual(r['minimal_first_segments'],2)
        self.assertTrue(r['combined']['boundary_checked']);self.assertEqual(r['module_grades'],[6,12,3])
    def test_steiner_guard(self):
        r=filling_pilot();self.assertFalse(r['endpoint_only_pool']['universal_nonfillability'])
    def test_full_moment(self):
        self.assertEqual(filling_pilot()['higher_moment_hostile'],{'zeroth':0,'first':0,'second':1})
    def test_tensor_rank(self):
        x=point(2,2,{(0,0):1,(1,1):1});self.assertIsNone(direction(x,2,2))
        self.assertIsNotNone(direction(point(2,2,{(0,0):1,(0,1):2,(1,0):3,(1,1):6}),2,2))
    def test_native_isogeny(self):
        r=isogeny_pilot();self.assertEqual(r['marked_cycle'],[[5,-4],[-4,5]])
        self.assertNotEqual(r['Chern_matrix'],r['marked_cycle']);self.assertEqual(len(r['edges']),9)
    def test_genus_and_cover_guards(self):
        r=isogeny_pilot();self.assertEqual(r['arithmetic_genus'],r['graph_betti1']+sum(r['vertex_genera']))
        self.assertNotEqual(r['complex_cover_degree'],r['tropical_cover_degree'])
    def test_strict_ports(self):
        for p in ({'mode':'theta-isogeny','promote':True},{'mode':'general-Hodge'},None,{'mode':[]},{'mode':{}}):
            with self.assertRaises(ValueError):receive_packet(p)

if __name__=='__main__':unittest.main()
