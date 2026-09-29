"""Exact supported triple geometry and boundary/overlap guards."""
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))

from theory319_geometry import (fixture, receive_packet, chain, cap, boundary,
                                cochain, evaluate, _whole, _removable, _face_chain)


class SupportedTriple319(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result=receive_packet(fixture())

    def test_literal_nonproduct_surgery_and_nonzero_boundary(self):
        r=self.result
        self.assertEqual(r['unit_product_top_simplices'],11250)
        self.assertEqual(r['unit_nonproduct_top_simplices'],11249)
        self.assertEqual(r['unit_ordinary_boundary_simplices'],6755)
        self.assertTrue(r['support_not_a_Cartesian_product'])
        self.assertTrue(r['algebraic_carrier_is_product'])
        self.assertFalse(r['nonproduct_algebraic_threefold_claimed'])
        c=chain()
        self.assertTrue(boundary(c))
        self.assertFalse(boundary(boundary(c)))
        removed,coef=_removable()[0]
        self.assertEqual(_whole()[removed],coef)
        self.assertNotIn(removed,c)
        for axis in range(3):
            self.assertFalse(cap({removed:coef},axis))
            self.assertEqual(cap(c,axis),_face_chain((axis,)))

    def test_all_faces_and_ordinary_boundaries_are_admissible(self):
        for r in self.result['nonempty_coordinate_face_receipts']:
            rank=len(r['axes'])
            self.assertEqual(r['chain_dimension'],6-2*rank)
            self.assertEqual(r['boundary_dimension'],5-2*rank)
            self.assertTrue(r['all_factor_orders_equal'])
        self.assertEqual(self.result['infinity_face_intersections'],0)
        self.assertTrue(self.result['all_26_coordinate_face_choices_admissible'])

    def test_nonempty_triple_faces_and_orientation(self):
        r=self.result
        self.assertEqual(r['nonempty_triple_intersections'],1)
        self.assertTrue(r['all_six_triple_cap_orders_equal'])
        self.assertEqual(r['unit_triple_intersection'],
                         [{'simplex':((4,4,4),),'coefficient':1}])
        self.assertEqual(r['triple_Thom_period'],1)
        self.assertEqual(evaluate(chain()),1)

    def test_actual_seven_member_overlap_cube(self):
        r=self.result['supported_overlap_cube']
        self.assertEqual(len(r['cube_checks']),7)
        self.assertEqual([x['ordered_link_product_period'] for x in r['cube_checks']], [1]*7)
        self.assertEqual(r['triple_overlap_torus_period'],1)
        self.assertEqual(r['triple_overlap_torus_simplices'],384)
        self.assertTrue(self.result['triple_overlap_torus_supported_on_nonproduct_chain'])
        self.assertEqual(r['local_link_period'],1)
        self.assertEqual(r['disk_boundary_flux'],1)
        self.assertFalse(r['disk_relative_primitive_vanishing_on_boundary_exists'])

    def test_boundary_flux_cannot_be_erased(self):
        bd=boundary(chain())
        self.assertEqual([evaluate(bd,(a,)) for a in range(3)],[1,1,1])
        # The zero primitive cannot solve the triple period equation:
        # Stokes would identify1 with its zero boundary evaluation.
        self.assertNotEqual(0,evaluate(chain()))
        # All corrections vanish on every relevant face of the removed
        # top simplex, because no projected edge contains the C vertex2.
        from itertools import combinations
        removed,_=_removable()[0]
        for size in range(4):
            for axes in combinations(range(3),size):
                degree=6-size
                for indices in combinations(range(7),degree+1):
                    self.assertEqual(cochain(tuple(removed[i] for i in indices),axes),0)

    def test_lone_simplex_noncommutation_hostile(self):
        r=self.result
        self.assertNotEqual(r['hostile_forward_triple_cap'],r['hostile_reverse_triple_cap'])
        self.assertEqual(r['hostile_boundary_triple_intersection_dimension'],0)
        self.assertEqual(r['hostile_required_boundary_dimension_upper_bound'],-1)
        self.assertFalse(r['all_unrestricted_caps_commute'])

    def test_alternate_surgery_and_signed_multiplicity(self):
        p=fixture();p['removed_shuffle']=89;p['multiplicity']=-2
        r=receive_packet(p)
        self.assertEqual(r['triple_Thom_period'],-2)
        self.assertEqual(r['boundary_primitive_fluxes'],[-2]*3)
        self.assertTrue(r['all_six_triple_cap_orders_equal'])
        self.assertNotEqual(r['represented_chain_sha256'],self.result['represented_chain_sha256'])

    def test_exact_input_guards(self):
        for key,value in [('coefficient','Q'),('multiplicity',True),('multiplicity',0),
                          ('multiplicity',11),('removed_shuffle',True),('removed_shuffle',90),
                          ('removed_shuffle',-1),('receiver','arbitrary-PL-chain')]:
            p=fixture();p[key]=value
            with self.subTest(key=key,value=value), self.assertRaises(ValueError):
                receive_packet(p)
        for ends in [[[0,0],[3,5],[-1,4]],[[False,2],[3,5],[-1,4]],
                     [[0,101],[3,5],[-1,4]],[[0,2],[3,5]]]:
            p=fixture();p['endpoints']=ends
            with self.assertRaises(ValueError):receive_packet(p)
        p=fixture();p['triple_period']=1
        with self.assertRaises(ValueError):receive_packet(p)

    def test_returned_packets_are_copy_isolated(self):
        r=receive_packet(fixture())
        r['supported_overlap_cube']['cube_checks'][0]['ordered_link_product_period']=999
        r['input']['endpoints'][0][0]=99
        fresh=receive_packet(fixture())
        self.assertEqual(fresh['supported_overlap_cube']['cube_checks'][0]['ordered_link_product_period'],1)
        self.assertEqual(fresh['input']['endpoints'][0][0],0)


if __name__=='__main__':
    unittest.main()
