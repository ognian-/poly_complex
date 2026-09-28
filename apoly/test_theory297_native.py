"""Run with the repository's pinned sympy-capable Python environment."""
import unittest
import theory297_native as n


class Native297Tests(unittest.TestCase):
    def test_integral_normalization(self):
        out = n.work2_checks()
        self.assertTrue(out['all_six_faces_zero'])
        self.assertEqual(out['normalized_integral_period'], '1/2')

    def test_native_commutator_and_conormal(self):
        out = n.native_checks()
        self.assertEqual(len(out['conormal_polynomials']), 7)

    def test_glued_higher_receiver(self):
        out = n.glued_checks()
        self.assertEqual(out['rational_betti'], [1, 0, 0, 1])
        self.assertEqual(out['higher_adic_facet_jets'], 2)


if __name__ == '__main__':
    unittest.main()
