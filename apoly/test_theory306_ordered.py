import unittest
from itertools import product
import sympy as s
from theory305_massey import A, B, C, U, R, mul, d1, d2, bar_period
from theory306_ordered import swap, D, V, S, dilation, symbolic_checks, construct, receipt


class OrderedSwapTests(unittest.TestCase):
    def test_all_variable_identities(self):
        checks = symbolic_checks()
        self.assertTrue(checks['swap_is_group_involution'])
        self.assertTrue(checks['pullback_R_equals_S_as_ordered_cochains'])

    def test_integer_native_involution_and_defining_system(self):
        for x, y, z in product(range(-2, 3), repeat=3):
            g, h = (x, y, z, 1), (y, z, x, -1)
            self.assertEqual(swap(swap(g)), g)
            self.assertEqual(swap(mul(g, h)), mul(swap(g), swap(h)))
            self.assertEqual(d1(D, g, h), B(g)*A(h))
            self.assertEqual(d1(V, g, h), B(g)*B(h))
            self.assertTrue(s.sympify(S(g, h)).is_Integer)

    def test_swap_is_not_just_negating_old_representative(self):
        g, h = (0, 1, 0, 0), (0, 0, 1, 0)
        self.assertEqual(R(g, h), 0)
        self.assertEqual(S(g, h), 1)
        self.assertEqual(S(g, h), R(swap(g), swap(h)))

    def test_full_ambiguity_does_not_erase_independence(self):
        result = receipt()
        self.assertEqual(result['representative_period_rows_R_S'], [[-1, 0, 0, 0], [0, 1, 0, 0]])
        self.assertEqual(result['independent_quotient_classes'], 2)
        self.assertFalse(result['zero_in_either_Massey_affine_set'])

    def test_ordered_correction_cannot_be_dropped(self):
        g, h, k = (0, 1, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0)
        self.assertEqual(d2(lambda a, b: B(a)*D(b), g, h, k), -1)
        self.assertEqual(d2(S, g, h, k), 0)

    def test_all_integer_scaling_and_swap_square(self):
        g, h = (3, 2, -1, 2), (-2, 3, 2, 1)
        for p, q in product(range(-3, 4), repeat=2):
            self.assertEqual(swap(dilation(g, p, q, 2)), dilation(swap(g), q, p, 2))
            coefficient = s.Integer(p)*(q-q*q)/2
            self.assertTrue(coefficient.is_Integer)
            self.assertEqual(S(dilation(g, p, q, 2), dilation(h, p, q, 2))-p*q*q*S(g, h),
                             coefficient*d1(D, g, h))

    def test_noncommuting_period_rejects(self):
        with self.assertRaises(ValueError):
            bar_period(S, (1, 0, 0, 0), (0, 1, 0, 0))

    def test_literal_parser(self):
        packet = {'elements': [[1, 2, 3, 4], [0, -1, 0, 0], [2, 0, 1, 0]], 'scales': [2, 3, 4]}
        self.assertEqual(construct(packet)['S_cocycle_defect'], 0)
        for bad in (True, 1.0, '1', 10**7):
            changed = dict(packet, scales=[bad, 1, 1])
            with self.assertRaises(ValueError):
                construct(changed)


if __name__ == '__main__':
    unittest.main()
