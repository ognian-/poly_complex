"""Exact arithmetic tests do not certify the topological completeness premise."""
import unittest
from itertools import product
import sympy as s
from apoly import theory296_integral as h


class IntegralCalibration(unittest.TestCase):
    def test_compact_gamma_and_ci_calibration(self):
        omega = h.Z+h.Z**3
        self.assertEqual(h.normalized_compact_periods(),
                         (omega/32768, omega/65536, omega/32768, omega/65536))
        first = s.Matrix([[0, 1, 0, 0], [0, 0, -1, 0],
                          [-1, 0, 0, 0], [0, 0, 0, -1]])/8
        self.assertEqual(h.translate_pairings(), first.col_join(-first))

    def test_all_deck_translates_reduce_to_eight(self):
        for powers in product(range(8), repeat=5):
            r = h.deck_phase(powers)
            for unit, alpha in zip((1, 3, 5, 7), h.ALPHAS):
                self.assertEqual(sum(a*b for a, b in zip(alpha[:5], powers)) % 8,
                                 unit*r % 8)

    def test_independent_pham_norm_calibration(self):
        self.assertEqual(h.pham_character_form(), (4, 4, 4, 4))
        columns = h.projected_delta_columns()
        self.assertEqual(32*(columns[:, 0].T*columns[:, 0])[0], s.Rational(1, 2048))
        self.assertEqual(sum(h.pham_character_form())/s.Integer(8**5), s.Rational(1, 2048))

    def test_missing_factorial_rejected_by_independent_norm(self):
        wrong_column = 2*h.projected_delta_columns()[:, 0]
        wrong_norm = 32*(wrong_column.T*wrong_column)[0]
        self.assertEqual(wrong_norm, s.Rational(1, 512))
        self.assertNotEqual(wrong_norm, sum(h.pham_character_form())/s.Integer(8**5))

    def test_generator_adapter_is_unit_not_integer_multiple(self):
        # Each 1-u=-u(1-u^-1); five factors give -U, an integral unit.
        for power in range(1, 8):
            self.assertEqual(h.red((1-h.Z**power)+h.Z**power*(1-h.Z**(8-power))), 0)
        self.assertEqual(h.red((-h.Z**5)*(-h.Z**3)), 1)

    def test_actual_degree_one_plane_e_character_control(self):
        chars = []
        for a, b, n in product(range(1, 8), range(1, 8), (1, 3, 5, 7)):
            alpha = (a, b, 2*n % 8, -n % 8, -n % 8, 2*n % 8)
            if sum(alpha) % 8 == 0:
                chars.append(alpha)
        self.assertEqual(len(chars), 24)
        self.assertFalse(any(all((alpha[i]+alpha[j]) % 8 == 0
                                for i, j in ((0, 2), (1, 5), (3, 4))) for alpha in chars))

    def test_literal_scheme_orbit_reduces_cycle_denominator_to_sixteen(self):
        self.assertEqual(h.geometric_projector_denominator(),
                         {"G_scheme_orbit_count": 8, "G_stabilizer_order": 64,
                          "signed_G_tau_scheme_count": 16, "integral_signed_cycle_multiplier": 16})

    def test_exact_membership_and_minimal_multipliers(self):
        for i in range(4):
            for multiple in range(1, 17):
                vector = [0]*4
                vector[i] = multiple
                self.assertEqual(h.lattice_test(vector)["integral_pairings"], multiple % 8 == 0)
        self.assertTrue(h.lattice_test((8, -16, 24, 0))["integral_pairings"])
        self.assertFalse(h.lattice_test((4, 4, 4, 4))["integral_pairings"])

    def test_rational_orthogonal_Gram_is_not_an_integrality_test(self):
        self.assertEqual((s.Matrix([1, 0, 0, 0]).T*32*s.eye(4)*s.Matrix([1, 0, 0, 0]))[0], 32)
        self.assertFalse(h.lattice_test((1, 0, 0, 0))["integral_pairings"])

    def test_float_complex_and_wrong_size_rejected(self):
        for vector in ((8.0, 0, 0, 0), (s.sqrt(2), 0, 0, 0), (True, 0, 0, 0), (8, 0, 0)):
            with self.assertRaises(ValueError):
                h.lattice_test(vector)
        with self.assertRaises(ValueError):
            h.deck_phase((0, 0, 0, 0, s.Rational(1, 2)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
