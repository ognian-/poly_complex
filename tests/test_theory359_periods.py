from copy import deepcopy
from fractions import Fraction as F
from itertools import permutations, product
import unittest
import theory359_periods as p
try:
    from sage.all import matrix, ZZ
except ImportError:
    matrix = None


class EllipticTube359(unittest.TestCase):
    def test_native_square_and_all_ninety_cycles(self):
        base = p.elliptic_tube_chain((3, 4))
        self.assertEqual(len(base), 36)
        # Independent product of the four directed square edges with normal T2.
        expected = {}
        for a, b in product(range(3), repeat=2):
            for vertex, axes, coefficient in (((0, 0, a, b), (0, 2, 3), 1),
                                               ((1, 0, a, b), (1, 2, 3), 1),
                                               ((0, 1, a, b), (0, 2, 3), -1),
                                               ((0, 0, a, b), (1, 2, 3), -1)):
                expected[p.native.cell_address(vertex, axes)] = coefficient
        self.assertEqual(base, expected)
        for item in p.family():
            chain = p.elliptic_tube_chain(*item)
            self.assertEqual(p.native.boundary(3, chain), {})
            coordinates = p.native.top_coordinates(chain)
            self.assertTrue(coordinates)
            self.assertFalse(any(kind == 'torus' for kind, _ in coordinates))
            self.assertEqual(p.native.inclusion(3, coordinates), chain)

    def test_all_projective_permutations_preserve_centres_and_inverse(self):
        for forward in permutations(range(5)):
            inverse = tuple(forward.index(i) for i in range(5))
            targets = {p.transform_origin(v, forward) for v in p.native.VERTICES}
            self.assertEqual(len(targets), 81)
            for v in p.native.VERTICES:
                self.assertEqual(p.transform_origin(p.transform_origin(v, forward), inverse), v)
            if matrix is not None:
                self.assertEqual(matrix(ZZ, p.phase_matrix(forward)).det(), p.permutation_sign(forward))

    @unittest.skipIf(matrix is None, 'installed Sage interpreter supplies exact lattices')
    def test_independent_compact_primitive_and_index_three_controls(self):
        receipt = p.compact_elliptic_receipt()
        self.assertEqual(receipt['puncture_smith_factors'], [1]*8)
        self.assertEqual(receipt['two_selected_commutators_smith'], [1]*10)
        self.assertEqual(receipt['two_augmentation_differences_smith'], [1]*9+[3])
        self.assertTrue(receipt['action_residuals_in_primitive_puncture_lattice'])

    @unittest.skipIf(matrix is None, 'installed Sage interpreter supplies exact CM comparison')
    def test_actual_cm_action_and_rational_map_normal_residual(self):
        receipt = p.cm_rational_map_receipt()
        self.assertTrue(receipt['Eisenstein_relation_exact'])
        self.assertTrue(receipt['symplectic_action_exact'])
        self.assertEqual(receipt['one_minus_action_determinant'], 3)
        self.assertFalse(receipt['global_X_to_fixed_E_rational_map_supplied'])
        self.assertFalse(receipt['KS_tensor_supplied'])

    @unittest.skipIf(matrix is None, 'installed Sage interpreter supplies exact lattices')
    def test_full_native_rank_saturation_and_global_period_relations(self):
        receipt = p.exact_family_receipt()
        self.assertEqual(receipt['native_tubes']['smith_nonzero'], [1]*40)
        self.assertEqual(receipt['combined_tubes_and_tori']['smith_nonzero'], [1]*44)
        self.assertEqual(receipt['inherited_tori_plus_twenty_selected_tubes']['smith_nonzero'], [1]*44)
        self.assertEqual(receipt['full_actual_algebraic_period_matrix_rank'], 44)
        self.assertTrue(receipt['full_actual_algebraic_periods_annihilate_native_relations'])
        self.assertEqual(receipt['naive_compact_norm_ideal']['smith_nonzero'], [1, 3])

    @unittest.skipIf(matrix is None, 'installed Sage interpreter supplies exact algebraic points')
    def test_exact_literal_points_at_every_segment_seam_and_all_pairs(self):
        for pair in p.PAIRS:
            points = [p.actual_point(pair, s, t, F(1, 4), (F(1, 3), F(1, 6)), 1, 2)
                      for s in range(4) for t in (F(0), F(1))]
            for i in range(4):
                self.assertEqual(points[2*i+1]['projective'], points[(2*i+2) % 8]['projective'])
            for point in points:
                self.assertEqual(point['equation_residual'], 0)
                self.assertTrue(point['all_coordinates_nonzero'])
        for segment in range(4):
            point = p.actual_point((0, 4), segment, F(1, 4), F(1, 4), (F(1, 3), F(1, 6)))
            self.assertEqual(point['equation_residual'], 0)

    def test_resonant_log_meridian_is_not_erased(self):
        # Nontrivial x character, trivial y character has a logarithmic residue.
        self.assertEqual(p.inherited_torus_form_on_tube((0, 3, 4), 1, (0, 3), 0, 0), (F(-2, 3), F(-1, 3)))
        self.assertNotEqual(p.inherited_torus_form_on_tube((0, 3, 4), 1, (0, 3)), (0, 0))

    def test_strict_ingress_rejects_source_casts_and_domain_changes(self):
        bad = [({'schema': 'SourceCard'},), ({'pair': [True, 4]},), ({'sheets': [True, 0]},),
               ({'radius': '1'},), ({'radius': '0'},), ({'radius': '0.25'},),
               ({'commutator': 'unoriented'},), ({'branch': 'principal-everywhere'},),
               ({'automatic_promotions': True},), ({'source_card_cast': True},), ({'original_C4_added': 1},)]
        for (changes,) in bad:
            packet = deepcopy(p.fixture()); packet.update(changes)
            with self.assertRaises(ValueError):
                p.receive_packet(packet)
        with self.assertRaises(ValueError):
            p.receive_packet({'accepted': True, 'output_sort': p.OUTPUT_SORT})

    @unittest.skipIf(matrix is None, 'installed Sage interpreter supplies literal ingress sample')
    def test_literal_native_ingress_profile(self):
        result = p.receive_packet(p.fixture())
        self.assertEqual(result['output_sort'], 'ActualSNCEllipticTubeConstruction359')
        self.assertTrue(result['analysis']['actual_equation_exact_zero'])
        self.assertEqual(result['analysis']['native_chain_boundary'], {})
        self.assertEqual(result['automatic_promotions'], 0)


if __name__ == '__main__':
    unittest.main()
