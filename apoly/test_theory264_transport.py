import unittest
from copy import deepcopy

from theory264_transport import *


class HigherTransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = coherence(fixture(4))

    def test_all_vertices_strict_interchange(self):
        self.assertTrue(all(all(x.values()) for x in self.receipt['vertex_strict_interchange']))

    def test_local_inclusion_and_projection_homotopies(self):
        self.assertTrue(all(all(x.values()) for x in self.receipt['local_comparison_checks']))

    def test_all_triangle_and_pasting_identities(self):
        self.assertTrue(all(self.receipt['coherence_checks'].values()))

    def test_composition_not_mislabeled_strict_and_associator_nonzero(self):
        out = self.receipt['composed_operator_coherence']
        self.assertTrue(all(out['checks'].values()))
        for key in ('binary_filler','associator_filler','binary_nonmultiplicativity',
                    'associator_defect'):
            self.assertTrue(out[key]['coefficients'],key)
        self.assertEqual(out['composite_shift_orders'],[2])
        self.assertEqual(out['triple_shift_orders'],[3])

    def test_independently_derived_composition_coefficients(self):
        out = self.receipt['composed_operator_coherence']
        def entry(name,row,col):
            return {(v['t'],v['shift']):v['matrix'][row][col]
                    for v in out[name]['coefficients'] if Q(v['matrix'][row][col])}
        # a=1+t, b=1+2t: alpha(u)=2*b^2/a*y, alpha(v)=a*u;
        # beta(u)=6*b*x; d(alpha)=a*b on u,v; d(beta)(u)=6*b^2*y.
        self.assertEqual(entry('binary_filler',1,2),
                         {(0,2):'2',(1,2):'6',(2,2):'2',(3,2):'-2'})
        self.assertEqual(entry('binary_filler',2,3),{(0,2):'1',(1,2):'1'})
        self.assertEqual(entry('associator_filler',0,2),{(0,3):'6',(1,3):'12'})
        for index in (2,3):
            self.assertEqual(entry('binary_nonmultiplicativity',index,index),
                             {(0,2):'1',(1,2):'3',(2,2):'2'})
        self.assertEqual(entry('associator_defect',1,2),
                         {(0,3):'6',(1,3):'24',(2,3):'24'})

    def test_horizontal_supplied_homotopies_and_actual_two_step_shift(self):
        out = self.receipt['horizontal_homotopy_pasting']
        self.assertTrue(all(out['checks'].values()))
        self.assertEqual(out['shift_orders'],[2])
        self.assertTrue(out['triangle_filler']['coefficients'])
        self.assertTrue(out['pasting_order_defect']['coefficients'])

    def test_independent_geometric_coefficients_of_both_triangle_fillers(self):
        for name,row,col in (('inclusion_triangle_filler',14,3),
                             ('projection_triangle_filler',4,9)):
            out = self.receipt['witnesses'][name]
            values = {(c['t'],c['shift']):c['matrix'][row][col] for c in out['coefficients']}
            self.assertEqual(values,{(0,1):'1',(1,1):'-1',(2,1):'1',(3,1):'-1'})

    def test_genuine_higher_fillers_and_nonzero_boundaries(self):
        for key in ('large_triangle','small_triangle','inclusion_triangle_filler',
                    'projection_triangle_filler'):
            self.assertTrue(self.receipt['witnesses'][key]['coefficients'],key)
        for key,value in self.receipt['hostile_residuals'].items():
            self.assertTrue(value['coefficients'],key)

    def test_nontrivial_hpl_not_zero_target_special_case(self):
        for key in ('nonzero_H_differential','H_differential_changed',
                    'nonzero_corrected_Roos_homotopy','higher_t_homotopy_coefficients'):
            self.assertTrue(self.receipt[key],key)

    def test_column_pasting_needs_no_t_gain(self):
        self.assertTrue(self.receipt['homotopies_need_not_have_t_gain'])
        p = fixture(1)
        self.assertTrue(all(coherence(p)['coherence_checks'].values()))

    def test_precision_reduction_of_every_witness(self):
        low = coherence(fixture(2))
        for key,high in self.receipt['witnesses'].items():
            truncated = deepcopy(high)
            truncated['coefficients'] = [c for c in high['coefficients'] if c['t']<2]
            self.assertEqual(low['witnesses'][key],truncated,key)

    def test_three_edge_associativity_and_inverses(self):
        raw = exact_input(fixture())
        a,b,c = (Jet(zshift(raw[k]),4) for k in
                 ('bond_homotopy','second_homotopy','direct_homotopy'))
        self.assertEqual(shear(c)*(shear(b)*shear(a)),shear(a+b+c))
        self.assertEqual((shear(c)*shear(b))*shear(a),shear(a+b+c))
        self.assertEqual(shear(-c)*shear(c),ident(20,4))

    def test_zero_triangle_strict_special_case(self):
        p = fixture()
        raw = exact_input(p)
        p['direct_homotopy'] = coefficients(raw['bond_homotopy']+raw['second_homotopy'])
        p['triangle_filler'] = coefficients(PolyMatrix(10,10))
        out = coherence(p)
        self.assertFalse(out['hostile_residuals']['direct_is_not_pasted']['coefficients'])
        self.assertTrue(all(out['coherence_checks'].values()))

    def test_high_order_triangle_defect_rejected_before_precision_one(self):
        p = fixture(1)
        zeros = zero(10,10).encoded()
        p['triangle_filler'] += [deepcopy(zeros) for _ in range(7)]
        p['triangle_filler'][7][0][2] = '13'
        with self.assertRaisesRegex(GuardError,'exact supplied triangle-filler'):
            coherence(p)

    def test_incorrect_supplied_filler_despite_valid_endpoints(self):
        p = fixture(1)
        # Changing R without changing U keeps all endpoint chain/homotopy
        # conditions valid. Only the independently supplied 2-cell guard fails.
        p['triangle_filler'][0][0][2] = '2'
        with self.assertRaisesRegex(GuardError,'exact supplied triangle-filler'):
            coherence(p)

    def test_closed_triangle_defect_with_no_possible_filler(self):
        z,one = zero(2,2).encoded(),identity(2).encoded()
        u = matrix([[0,1],[0,0]],2,2).encoded()
        p = {'base':{'coefficient':'Q[[t]]','topology':'uniform-t-adic-product',
            'degrees':[0,1],'H_degrees':[0,1],'d':z,'e':z,'i':one,'p':one,'h':z,
            'delta':[z],'bond0':[one],'bond':[one],'comparison_bond':[one],
            'bond_homotopy':[z],'precision':1},
            'second_bond':[one],'second_homotopy':[z],'direct_homotopy':[u],
            'triangle_filler':[z]}
        # D=0: U is a valid nonzero homotopy, while every degree -2 boundary is 0.
        with self.assertRaisesRegex(GuardError,'exact supplied triangle-filler'):
            coherence(p)

    def test_wrong_triangle_sign_rejected(self):
        p = fixture()
        raw = exact_input(p)
        p['triangle_filler'] = coefficients(-raw['triangle_filler'])
        with self.assertRaisesRegex(GuardError,'exact supplied triangle-filler'):
            coherence(p)

    def test_high_order_second_homotopy_defect_rejected(self):
        p = fixture(1)
        p['second_homotopy'] += [zero(10,10).encoded() for _ in range(5)]
        p['second_homotopy'][5][0][1] = '17'
        with self.assertRaisesRegex(GuardError,'exact second bond-homotopy'):
            coherence(p)

    def test_direct_homotopy_endpoint_guard(self):
        p = fixture(1); p['direct_homotopy'][-1][0][1] = '19'
        with self.assertRaisesRegex(GuardError,'exact direct bond-homotopy'):
            coherence(p)

    def test_filler_degree_guard(self):
        p = fixture(); p['triangle_filler'][0][0][0] = '1'
        with self.assertRaises(GuardError): coherence(p)

    def test_missing_filler_not_inferred(self):
        p = fixture(); del p['triangle_filler']
        with self.assertRaisesRegex(GuardError,'exact higher-coherence fields'):
            coherence(p)

    def test_invalid_rational_normalized_to_guard(self):
        p = fixture(); p['triangle_filler'][0][0][2] = 'not rational'
        with self.assertRaises(GuardError): coherence(p)

    def test_float_not_silently_coerced(self):
        p = fixture(); p['triangle_filler'][0][0][2] = 0.5
        with self.assertRaises(GuardError): coherence(p)

    def test_topology_and_coefficient_remain_supplied(self):
        for field,value in (('topology','solid'),('coefficient','Z[[t]]')):
            p = fixture(); p['base'][field] = value
            with self.assertRaises(GuardError): coherence(p)

    def test_no_authority_inflation(self):
        self.assertEqual(self.receipt['automatic_promotions'],0)
        self.assertFalse(self.receipt['solid_fixture_realization_verified'])
        self.assertFalse(self.receipt['lean_verified'])


if __name__ == '__main__':
    unittest.main()
