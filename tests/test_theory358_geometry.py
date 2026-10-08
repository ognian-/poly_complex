import unittest
from theory358_geometry import (affine_prism, cubic_plane_census, cubic_plane_lifts,
    fixture, gale_fourfold, gf4mul, hermitian_cubic_saturation, higher_thimble,
    nonconstant_multirees, primitive_seventh_root_fourfactor, receive_packet, restrict)


class Theory358GeometryTests(unittest.TestCase):
    def test_complete_two_adic_plane_obstruction(self):
        census = cubic_plane_census(2)
        self.assertEqual(census['ambient_grassmannian_points'], 1395)
        self.assertEqual(census['contained_planes'], 6)
        lifted = cubic_plane_lifts(census)
        self.assertEqual([x['contained_plane_charts'] for x in lifted['levels']], [6, 8, 7, 2, 0])
        self.assertTrue(lifted['rational_plane_excluded_by_proper_specialization'])
        self.assertFalse(lifted['geometric_plane_over_extension_excluded'])

    def test_pointwise_zero_is_not_polynomial_zero_over_F2(self):
        # This cubic vanishes at every F2-point but is a nonzero polynomial.
        poly = {(2, 1, 0, 0, 0, 0): 1, (1, 2, 0, 0, 0, 0): 1}
        rows = [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0]]
        self.assertEqual(len(restrict(poly, rows, 2)), 2)

    def test_changed_gale_parameters_and_duplicate_guard(self):
        r = gale_fourfold((0, 2, 3, 5, 8, 13))
        self.assertEqual(r['generic_map_degree'], 192)
        self.assertEqual(r['graph_to_plane_degree'], 32)
        self.assertEqual(r['target_middle_gram'], [[1, 0], [0, 1]])
        with self.assertRaises(ValueError): gale_fourfold((0, 0, 2, 3, 4, 5))
        with self.assertRaises(ValueError): gale_fourfold(('0', '0/1', '2', '3', '4', '5'))

    def test_actual_hermitian_line_lattice(self):
        for a in range(4):
            for b in range(4):
                for c in range(4): self.assertEqual(gf4mul(gf4mul(a, b), c), gf4mul(a, gf4mul(b, c)))
        r = hermitian_cubic_saturation()
        self.assertEqual((r['line_count'], r['gram_determinant']), (27, 1))
        self.assertFalse(r['general_Hermitian_saturation'])

    def test_integral_seams_and_changed_multirees(self):
        self.assertEqual(higher_thimble(5)['integral_simplices'], 32)
        self.assertEqual(higher_thimble(7)['integral_simplices'], 128)
        self.assertTrue(affine_prism(4)['integral_full_seam_identity'])
        self.assertTrue(affine_prism(6)['integral_full_seam_identity'])
        r = nonconstant_multirees()
        self.assertTrue(r['nonconstant'])
        self.assertFalse(r['geodesic_source_simplex_guard'])
        self.assertEqual(primitive_seventh_root_fourfactor()['balanced_quadruples'], 90)

    def test_ingress_rejects_metadata_and_authority_coefficient_changes(self):
        with self.assertRaises(ValueError): receive_packet({'title': 'source metadata'})
        for key, value in [('automatic_promotions', 1), ('source_card_cast', True), ('coefficient', 'C-only')]:
            p = fixture(); p[key] = value
            with self.assertRaises(ValueError): receive_packet(p)
        self.assertEqual(receive_packet(fixture())['analysis']['result']['output_sort'], 'Theory358GeometricReceiverConstruction')


if __name__ == '__main__': unittest.main()
