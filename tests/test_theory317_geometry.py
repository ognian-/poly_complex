import copy
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory317_geometry as g


class Geometry317(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.receipt=g.receive_packet(g.fixture())
    def test_actual_threefold_and_all_face_orders(self):
        self.assertEqual(self.receipt['selected_chain_top_simplices'],46080)
        self.assertEqual(self.receipt['triple_order_checks'],48)
        self.assertEqual(self.receipt['generator_face_comparison_checks'],54)
        self.assertTrue(self.receipt['topological_boundary_zero'])
    def test_all_generator_refinement(self):
        self.assertEqual(g._generator_checks(),54)
        self.assertEqual(len(g.geometric_chain((4,-1,-1))),384)
        self.assertEqual(len(g.geometric_chain((4,5,-1))),8)
        self.assertEqual(g.geometric_chain((4,5,4)),{((4,5,4),):1})
    def test_actual_period_obstruction(self):
        self.assertEqual(self.receipt['Thom_periods_on_coordinate_spheres'],[1,1,1])
        self.assertFalse(self.receipt['nested_exact_cochain_pullback_comparison_exists'])
        self.assertFalse(self.receipt['arbitrary_PL_to_Chow'])
    def test_independent_equivariance_failure(self):
        self.assertEqual(g.action_defect(),[{'fixed':[0],'chain':[[[3,6],1]]}])
    def test_noncommuting_caps_on_unrestricted_chain(self):
        s=((0,0,2),(1,0,2),(4,0,2),(4,1,2),(4,4,2))
        forward=g.cap(g.cap({s:1},0,4),1,4)
        backward=g.cap(g.cap({s:1},1,4),0,4)
        self.assertEqual(forward,{((4,4,2),):1});self.assertEqual(backward,{})
    def test_literal_hostiles(self):
        for key,value in [('coefficient','Q'),('endpoints',[[0,0],[1,2],[3,4]]),('endpoints',[[False,2],[1,2],[3,4]]),
                          ('selected_faces',[True,-1,-1]),('selected_faces',[0,-1,-1]),('claimed_correction',True)]:
            p=g.fixture();p[key]=value
            with self.assertRaises(ValueError):g.receive_packet(p)
    def test_cached_chains_are_not_mutable_outputs(self):
        a=g.geometric_chain((4,5,4));a.clear()
        self.assertEqual(g.geometric_chain((4,5,4)),{((4,5,4),):1})


if __name__=='__main__':unittest.main()
