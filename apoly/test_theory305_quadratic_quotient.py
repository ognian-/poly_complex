import itertools
import json
import unittest

from theory257_adjudication import ROOT, file_sha
from theory305_quadratic_quotient import analyze, quadratic_data, rref_binary, reconstruct


class QuadraticQuotientTests(unittest.TestCase):
    def test_hyperbolic_and_anisotropic_planes(self):
        for W, zeros, arf in (([[0, 2], [2, 0]], 3, 0),
                              ([[4, 2], [2, 4]], 1, 1)):
            out = analyze(W)
            self.assertEqual(out['total_zero_count_including_zero'], zeros)
            self.assertEqual(out['Arf_invariant'], arf)
            self.assertEqual(out['polar_rank'], 2)

    def test_zero_radical_and_nonzero_radical(self):
        zero = analyze([[-8]])
        self.assertEqual(zero['total_zero_count_including_zero'], 2)
        nonzero = analyze([[-4]])
        self.assertEqual(nonzero['total_zero_count_including_zero'], 1)
        self.assertFalse(nonzero['quotient_quadratic_form_descends'])
        self.assertIsNone(nonzero['Arf_invariant'])

    def test_radical_multiplier(self):
        W = [[0, 2, 0], [2, 0, 0], [0, 0, 8]]
        out = analyze(W)
        self.assertEqual(out['radical_dimension'], 1)
        self.assertEqual(out['total_zero_count_including_zero'], 6)

    def test_all_small_forms_against_direct_count(self):
        # All 64 ternary quadratic polynomials: 3 linear and 3 mixed bits.
        for coefficients in itertools.product(range(2), repeat=6):
            a, b, c, d, e, f = coefficients
            W = [[4*a, 2*d, 2*e], [2*d, 4*b, 2*f], [2*e, 2*f, 4*c]]
            q, polar = quadratic_data(W)
            out = analyze(W)
            self.assertEqual(out['total_zero_count_including_zero'],
                             sum(q(v) == 0 for v in range(8)))
            for x, y in itertools.product(range(8), repeat=2):
                bilinear = sum(((x >> i) & 1) * ((polar[i] & y).bit_count() % 2)
                               for i in range(3)) % 2
                self.assertEqual(q(x ^ y), q(x) ^ q(y) ^ bilinear)

    def test_scope_guards(self):
        for W in ([], [[-2]], [[0, 1], [1, 0]], [[0, 2], [0, 0]], [[True]], [[4.0]]):
            with self.assertRaises(ValueError):
                analyze(W)
        with self.assertRaises(ValueError):
            analyze([[0, 2], [2, 0]], max_quotient_dimension=1)
        with self.assertRaises(ValueError):
            rref_binary([8], 3)

    def test_actual_complete_isotropy_not_complete_short_vectors(self):
        out = reconstruct()
        q = out['quadratic_quotient']
        self.assertEqual(q['quotient_elements_enumerated'], 4096)
        self.assertEqual(q['nonzero_isotropic_count'], 2**122 + 2**116 - 1)
        self.assertFalse(q['short_vector_search_performed'])
        self.assertFalse(out['eight_saturation_proved'])
        frozen = json.loads((ROOT/'theory305-quadratic-quotient.json').read_text())
        self.assertEqual(out, frozen)
        for source in frozen['sources']:
            self.assertEqual(source['sha256'], file_sha(ROOT/source['path']))


if __name__ == '__main__':
    unittest.main()
