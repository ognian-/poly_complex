"""Exact finite regression/hostile checks for the native Theory298 packet."""
import unittest
import theory298_native as n


class Theory298NativeTests(unittest.TestCase):
    def test_integral_power_family(self):
        out = n.work2_family()
        self.assertEqual([r['period_mod_Z'] for r in out['rows']], ['1/2', '0', '1/2', '0', '1/2', '0', '1/2'])
        self.assertTrue(all(r['normalized_all_faces_zero'] for r in out['rows']))

    def test_conormal_presentation(self):
        out = n.conormal_checks()
        self.assertEqual(out['basis_change_determinant'], '1')
        self.assertTrue(out['central_action_rejected'])
        self.assertFalse(out['full_conormal_spanning_claimed'])

    def test_torus_ring_and_higher_completion(self):
        out = n.torus_checks()
        self.assertEqual(out['cell_counts'], [9, 27, 18])
        self.assertEqual(out['rational_betti'], [1, 2, 1])
        self.assertEqual(out['Whitney_alpha_beta_period'], '1')
        self.assertTrue(out['adic_inverse_and_truncation'])

    def test_bad_family_bounds_rejected(self):
        for bound in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                n.work2_family(bound)
            with self.assertRaises(ValueError):
                n.conormal_checks(bound)


if __name__ == '__main__':
    unittest.main()
