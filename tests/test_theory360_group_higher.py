import unittest
import json
from copy import deepcopy
from fractions import Fraction as Q
import theory360_group_higher as t

class ChangedGroupHigherTests(unittest.TestCase):
    def test_genuinely_balanced_dense_two_star_both_signs(self):
        for orientation in (-1,1):
            result=t.receive_two_star(t.two_star_packet(orientation=orientation))
            self.assertEqual(result['exact_global_modular_optimum'],'1/35')
            self.assertEqual(len(result['twelve_recovered_leaf_phases']),12)
            self.assertEqual(result['independent_phase_parameter_rank'],13)
            self.assertTrue(result['all85periods_retained'])
    def test_actual_hall_wall_and_changed_balanced_parameters(self):
        _,_,aa,bb=t.stars()
        left={a:Q(1,48) for a in aa};right={a:Q(1,48) for a in bb}
        left[0]=Q(1,8);right[8]=Q(1,8)
        # Both common-sink Hall equality and modular centeredcut equality.
        result=t.receive_two_star(t.two_star_packet(left,right))
        self.assertEqual(result['exact_global_modular_optimum'],'1/28')
        self.assertEqual(result['cut_phase'],'1/2')
    def test_two_star_essential_guards(self):
        fixture=t.two_star_packet()
        cases=[]
        x=deepcopy(fixture);x['orientation']=True;cases.append(x)
        x=deepcopy(fixture);x['automatic_promotions']=True;cases.append(x)
        x=deepcopy(fixture);x['roots'][0]=False;cases.append(x)
        x=deepcopy(fixture);x['left_amplitudes'][0][1]='1/139';cases.append(x)
        x=deepcopy(fixture);x['input_cochain'][0][1]='1/10';cases.append(x)
        x=deepcopy(fixture);x['given_integer_cochain'][0][1]='1/2';cases.append(x)
        for x in cases:
            with self.assertRaises((ValueError,ArithmeticError)):t.receive_two_star(x)
        _,_,aa,bb=t.stars();left={a:Q(1,600) for a in aa};right={a:Q(1,600) for a in bb}
        left[0]=Q(19,100);right[8]=Q(19,100)
        with self.assertRaisesRegex(ValueError,'Hall'):t.receive_two_star(t.two_star_packet(left,right))
    def test_original_nonabelian_integral_filtration(self):
        result=t.receive_d8_filtration(t.d8_filtration_packet())
        self.assertEqual(result['grades'][0]['nonunit_smith_factors'],[2,2])
        self.assertEqual(result['grades'][1]['nonunit_smith_factors'],[2,2,2,2])
        self.assertEqual(result['grades'][1]['phi_source_order'],2)
        self.assertEqual(result['grades'][2]['dimension_subgroup'],[[0,0]])
        self.assertTrue(result['rational_hostile']['all_graded_targets_zero'])
    def test_actual_kernel_cover_and_failed_commutator_disk(self):
        result=t.receive_d8_cover(t.d8_cover_packet())
        self.assertEqual(result['kernel_free_rank'],105)
        self.assertEqual(len(result['kernel_basis']),105)
        self.assertTrue(result['deck_actions_noncommute'])
        self.assertFalse(result['original_Z4_quotient_factorization'])
        self.assertEqual(result['failed_commutator_disk']['D8_value'],[2,0])
        self.assertEqual(result['separate_D8_presentation']['actual_pi2_integral_rank'],15)
        self.assertEqual(len(result['separate_D8_presentation']['actual_original_native_attaching_words']),15)
    def test_nonmonic_integral_exterior_segment(self):
        result=t.integral_exterior_segment()
        self.assertEqual(result['complete_integral_kernel_rank'],5)
        self.assertEqual(result['coefficient_two_omission_residual'],[0,0,0,-1])
        self.assertFalse(result['actual_topological_higher_map_supplied'])
    def test_group_filtration_ingress_cannot_abelianize(self):
        x=t.d8_filtration_packet();x['multiplication_table'][1][4]=x['multiplication_table'][4][1]
        with self.assertRaises(ValueError):t.receive_d8_filtration(x)
        x=t.d8_filtration_packet();x['coefficient_ring']='Q[D8]'
        with self.assertRaises(ValueError):t.receive_d8_filtration(x)
        x=t.d8_cover_packet();x['source_group']='Z4'
        with self.assertRaises(ValueError):t.receive_d8_cover(x)
        x=t.d8_cover_packet();x['actual_based_native_loops'][0]=list(reversed(x['actual_based_native_loops'][0]))
        with self.assertRaises(ValueError):t.receive_d8_cover(x)

if __name__=='__main__':unittest.main()
