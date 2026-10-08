"""Independent exact identities/hostile guards for bounded geometry companions."""
import json
from pathlib import Path
import sys
import unittest
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory357_geometry as g


class GeometryTests(unittest.TestCase):
    def test_field_and_exterior_signs(self):
        self.assertEqual(g.I*g.I,g.k(-1));self.assertEqual(g.U*g.U,g.k(2))
        self.assertEqual(g.J*g.J,g.k(-2))
        a,b=g.gen(0),g.gen(1)
        self.assertEqual(g.wedge(a,b),g.scale(g.wedge(b,a),-1))
        self.assertEqual(g.wedge(a,a),{})
        with self.assertRaises(TypeError):g.K((1.0,0,0,0))
    def test_cm_complete_labels_and_entire_kernels(self):
        c=g.cm_certificate()
        self.assertTrue(c['non_permutation']);self.assertEqual(c['balances'],[0,0])
        self.assertTrue(all(c['eigenchecks']));self.assertTrue(all(c['kernel_checks']))
        self.assertTrue(c['kernel_identity']);self.assertEqual(c['period'],['0','0','4','0'])
        self.assertEqual(c['output_codimension'],2);self.assertEqual(c['rational_part_terms'],[64]*4)
        self.assertTrue(c['rational_parts_disjoint']);self.assertEqual(c['koszul_swaps']%2,0)
        self.assertTrue(g.cm_isogeny_polynomial_probe()['quotient_equation'])
    def test_gale_projection_formula_and_independent_eta_square(self):
        c=g.gale_certificate();self.assertTrue(c['orthogonal']);self.assertTrue(c['basepoint_free'])
        self.assertTrue(c['projection_formula']);self.assertEqual(c['push_pull'],[[16,0],[0,16]])
        self.assertEqual(c['primitive_source_eta'],[0,0,-1,1,0,0])
        self.assertEqual(g.matmul(c['push_H2'],[[v] for v in c['primitive_source_eta']]),[[0],[4]])
        gram=[[0]*6 for _ in range(6)]
        gram[0][5]=gram[5][0]=1;gram[1][4]=gram[4][1]=-1;gram[2][3]=gram[3][2]=1
        self.assertEqual(g.matmul([c['primitive_source_eta']],g.matmul(gram,[[v] for v in c['primitive_source_eta']])),[[-2]])
        eta=g.add(g.wedge(g.gen(1),g.gen(2)),g.scale(g.wedge(g.gen(0),g.gen(3)),-1))
        self.assertEqual(g.wedge(eta,eta),{(0,1,2,3):g.k(-2)})
    def test_integral_thimble_and_global_deck(self):
        c=g.thimble_certificate();self.assertTrue(c['sphere_boundary_zero'])
        self.assertTrue(c['cone_boundary_equals_sphere']);self.assertEqual(c['integral_cone_tetrahedra'],8)
        self.assertEqual(c['sample']['quadric_residual'],['0']*4)
        c=g.retained_choice_certificate();self.assertTrue(c['deck_matrix_identity'])
        self.assertTrue(c['determinant_equation']);self.assertFalse(c['single_choice_deck_lift'])
    def test_triangle_retract_fixes_old_path(self):
        for b in [(F(1,2),F(1,2),0),(0,F(1,3),F(2,3)),(F(1,3),)*3]:
            r=g.triangle_retract(b);self.assertEqual(sum(r),1);self.assertEqual(min(r[0],r[2]),0)
            self.assertEqual(g.triangle_retract(r),r)
        self.assertEqual(g.triangle_retract((F(1,2),F(1,2),0)),(F(1,2),F(1,2),0))
        c=g.expansion_certificate();self.assertTrue(c['boundary_squared'])
        self.assertTrue(c['degree_one_homotopy']);self.assertTrue(c['degree_two_homotopy'])
        with self.assertRaises(ValueError):g.triangle_retract((1,1,1))
    def test_literal_cubic_obstruction(self):
        data=json.loads((Path(__file__).resolve().parents[1]/'theory329-scroll-receiver.json').read_text())
        c=g.cubic_native_plane_probe(data['integral_cubic'])
        self.assertTrue(c['linear_coefficients_exact']);self.assertTrue(c['normalized_t2u_constant_nine'])
        self.assertEqual(g.det([[3,3,1],[3,7,0],[1,0,3]]),29)
        for r in range(-10,11):self.assertEqual(g.det([[3,3,1],[3,7,r],[1,r,3]])%3,2)
        with self.assertRaises(ValueError):g.parse_polynomial('__import__("os")',g.variables(('x',)))
    def test_building_incidence_and_twist(self):
        c=g.building_certificate();self.assertTrue(c['incidence_preserved'])
        self.assertTrue(c['phase_ds_equal_beta']);self.assertEqual(c['subgroup_indices'],[7,7])
        self.assertFalse(c['integral_lattice_automorphism']);self.assertFalse(c['nontrivial_endpoint_H2'])
    def test_finite_actual_point_prism_and_field_guards(self):
        c=g.point_prism_certificate();self.assertEqual(c['generic_branch_lengths'],[2,2])
        self.assertEqual(c['crystalline_length'],4);self.assertEqual(c['Frobenius_denominator'],'phi(xi)^r')
        with self.assertRaises(ValueError):g.point_prism_certificate(0,2)
        self.assertEqual(g.inseparable_certificate()['milnor_degree_scalars'],[2,4])
        self.assertEqual(g.inseparable_certificate()['inverse_scalars'],[3,4])
        self.assertFalse(g.inseparable_certificate(2)['prime_to_characteristic_guard'])
    def test_cube_metric_density_observer_and_outside_guard(self):
        c=g.cube_chart_certificate((F(1,4),F(1,4)))
        self.assertEqual(c['metric_determinant'],'8/7');self.assertTrue(c['determinant_identity'])
        self.assertFalse(c['uniform_surface_law']);self.assertFalse(c['adaptive_message_posterior_proved'])
        self.assertNotEqual(c['density_to_surface_squared_up_to_cube_normalization'],g.cube_chart_certificate((0,0))['density_to_surface_squared_up_to_cube_normalization'])
        with self.assertRaises(ValueError):g.cube_chart_certificate((F(1),0))


if __name__=='__main__':unittest.main()
