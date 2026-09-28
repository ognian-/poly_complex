"""Independent checking of the new native action and frozen norm sidecar."""
import json
import unittest
import sympy as sp
from sage.all import ZZ, GF, matrix
from theory257_adjudication import ROOT
from theory304_lattice import unpack_matrix
from theory306_lattice import generator_action, curve_image, validate_permutation


class NativeSymmetryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old = json.loads((ROOT / 'theory304-integral-lattice.json').read_text())
        cls.finite = json.loads((ROOT / 'theory305-integral.json').read_text())
        cls.new = json.loads((ROOT / 'theory306-integral.json').read_text())

    def test_odd_phase_needs_actual_cofactor(self):
        permutation = (0, 2, 1, 3)
        for t in range(4):
            target, sign, h = curve_image(('surface4', (0, 1, 2, 3), t), permutation)
            self.assertEqual(sign, (-1) ** t)
            self.assertEqual(h, 2 * (t % 2))
        G = matrix(ZZ, unpack_matrix(self.old['gram']))
        actual = matrix(ZZ, generator_action(permutation))
        wrong = matrix(ZZ, generator_action(permutation, True))
        self.assertEqual(actual * G * actual.transpose(), G)
        self.assertNotEqual(wrong * G * wrong.transpose(), G)

    def test_polynomial_factor_cofactor_identity(self):
        x, y, R = sp.symbols('x y R')
        for t in range(4):
            A = (-1) ** t * x ** 4 + y ** 4
            swapped = R - sp.I * (x ** 4 + (-1) ** t * y ** 4)
            target = R - sp.I * A if t % 2 == 0 else R + sp.I * A
            self.assertEqual(sp.expand(swapped - target), 0)
            self.assertEqual(sp.expand((R - sp.I * A) * (R + sp.I * A) - (R ** 2 + A ** 2)), 0)

    def test_integral_isometries_and_coxeter(self):
        B = matrix(ZZ, unpack_matrix(self.old['primitive_full_curve_lattice']['basis_gram']))
        one = matrix.identity(ZZ, 175)
        actions = [matrix(ZZ, unpack_matrix(p['primitive_original_column_action'])) for p in self.new['native_generators']]
        for action in actions:
            self.assertEqual(action.transpose() * B * action, B)
            self.assertEqual(action * action, one)
            self.assertEqual(abs(action.det()), 1)
        self.assertEqual((actions[0] * actions[1]) ** 3, one)
        self.assertEqual((actions[1] * actions[2]) ** 3, one)
        self.assertEqual(actions[0] * actions[2], actions[2] * actions[0])

    def test_radical_is_not_discarded_and_norm_corrected(self):
        R = matrix(ZZ, unpack_matrix(self.finite['reduced_gram']))
        L = matrix(ZZ, unpack_matrix(self.new['twice_half_vector_lifts_reduced_coordinates']))
        N = matrix(ZZ, unpack_matrix(self.new['four_times_positive_representative_norm_gram']))
        self.assertEqual(L.ncols(), 123)
        self.assertEqual(L.transpose() * (-R) * L, N)
        for packet in self.new['native_generators']:
            S = matrix(ZZ, unpack_matrix(packet['primitive_reduced_column_action']))
            A = matrix(ZZ, unpack_matrix(packet['quotient_then_radical_column_action']))
            C = matrix(ZZ, unpack_matrix(packet['representative_lattice_correction']))
            self.assertEqual(matrix(GF(2), A)[:12, 12:], 0)
            self.assertEqual(S * L, L * A + 2 * C)
            image = L * A + 2 * C
            self.assertEqual(image.transpose() * (-R) * image, N)
            # A word can have nonzero binary carries. They are integral
            # lattice corrections, not permission to erase radical bits.
            from sage.all import vector
            word = vector(ZZ, [1] * 123)
            raw = A * word
            beta = vector(ZZ, [v % 2 for v in raw])
            carry = vector(ZZ, [(v - b) // 2 for v, b in zip(raw, beta)])
            self.assertEqual(S * L * word, L * beta + 2 * (C * word + L * carry))
        self.assertTrue(all(N[j, j] > 0 for j in range(12, 123)))

    def test_no_search_promotion_and_literal_guards(self):
        for key in ('radical_coordinates_erased', 'coset_minima_enumerated',
                    'all_isotropic_orbits_classified', 'eight_saturation_proved', 'integral_NS_generation_proved'):
            self.assertFalse(self.new[key])
        for value in ([0, 1, 2, 3], (True, 1, 2, 3), (0, 0, 2, 3)):
            with self.assertRaises(ValueError):
                validate_permutation(value)


if __name__ == '__main__':
    unittest.main()
