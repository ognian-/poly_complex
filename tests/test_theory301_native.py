"""Exact companions and hostile tests for the restricted tensor presentation."""
import unittest

import sympy as sp

from apoly import theory301_native as native


class Theory301NativeTests(unittest.TestCase):
    def test_coefficient_composition_and_prefix_transport(self):
        for n in range(5):
            for m in range(5):
                for coefficient in (native.B, native.U, native.S):
                    self.assertEqual(sp.cancel(native.transport(n, native.action(m)[coefficient], m)
                                               -native.action(n+m)[coefficient]), 0)
                for q in (native.B, native.S-native.B, native.S**2+native.B+1):
                    self.assertEqual(sp.cancel(native.transport(n, native.prefix_denominator(m, q), m)
                                               -native.prefix_denominator(n+m, q)), 0)

    def test_universal_relations_reconstructed_without_closed_formula(self):
        # Independently eliminate u_j,s_j from the relative-field gluing.
        coefficient_b, coefficient_u, coefficient_s = native.B, native.U, native.S
        for n, y in enumerate(native.variables(6), 1):
            coefficient_s = sp.expand(coefficient_s+coefficient_b*coefficient_u)
            coefficient_u = -coefficient_u
            coefficient_b = y
            self.assertEqual(native.action(n), {native.B: coefficient_b,
                                               native.U: coefficient_u,
                                               native.S: coefficient_s})

    def test_middle_inverse_is_not_lost(self):
        left = native.PrefixFraction(1, 1, ((1, native.B),))
        result = left.star(native.PrefixFraction(1))
        self.assertEqual(result.value, 1/native.variables(2)[0])
        self.assertEqual(result.denominators, ((1, native.B),))
        self.assertEqual(native.PrefixFraction(1).star(left).value,
                         1/native.variables(2)[1])

    def test_balancing_over_entire_K_not_only_polynomials(self):
        b, s, u = native.B, native.S, native.U
        a = native.PrefixFraction(0, b+u, ((0, b-s),))
        m = native.PrefixFraction(1, b+native.variables(1)[0], ((1, b),))
        n = native.PrefixFraction(2, s+native.variables(2)[1], ((1, s), (2, b-s)))
        self.assertEqual(sp.cancel(m.star(a).star(n).value-m.star(a.star(n)).value), 0)
        self.assertIn((1, b-s), m.star(a).denominators)

    def test_rational_associativity_with_prefix_zero_coefficients(self):
        b, s, u = native.B, native.S, native.U
        x = native.PrefixFraction(1, u+b, ((0, b-s), (1, b)))
        y = native.PrefixFraction(2, 1, ((0, s), (1, b-s), (2, b)))
        z = native.PrefixFraction(1, s+u, ((0, b+1), (1, s)))
        self.assertEqual(sp.cancel(x.star(y).star(z).value-x.star(y.star(z)).value), 0)
        self.assertEqual(x.star(y).star(z).denominators, x.star(y.star(z)).denominators)
        unit = native.PrefixFraction(0)
        self.assertEqual(unit.star(x).value, x.value)
        self.assertEqual(x.star(unit).value, x.value)

    def test_actual_rational_receiver_word(self):
        result = native.rational_receiver_check()
        self.assertEqual(result["prefix_denominators"], [1, 2, 3])
        self.assertFalse(result["native_field_section_assumed"])

    def test_noncentral_coefficients_and_no_endpoint_shortcut(self):
        e = native.PrefixFraction(1)
        s = native.PrefixFraction(0, native.S)
        self.assertEqual(sp.cancel(e.star(s).value-s.star(e).value), native.B*native.U)
        b = native.PrefixFraction(0, native.B)
        self.assertEqual(e.star(b).value, native.variables(1)[0])
        self.assertNotEqual(e.star(b).value, b.star(e).value)
        # phi2(b-s) = Y2-g+uY1 still does not acquire a Y1 factor.
        y1, y2 = native.variables(2)
        self.assertEqual(native.prefix_denominator(2, native.B-native.S).subs(y1, 0),
                         y2-native.S-native.B*native.U)

    def test_certificate_and_exact_input_guards(self):
        for n in (-1, True, 1.0, "1"):
            with self.assertRaises(ValueError):
                native.action(n)
        for value in ("b", True, 1.0, sp.oo, sp.nan, sp.sin(native.B), sp.Symbol("foreign")):
            with self.assertRaises(ValueError):
                native.transport(1, value)
        bad = ((1, 1/native.B, ()), (1, 1, ((2, native.B),)),
               (1, 1, ((1, 0),)), (1, 1, ((1, 1/native.B),)),
               (1, 1, ((1, native.variables(1)[0]),)), (1, 1, []))
        for args in bad:
            with self.assertRaises(ValueError):
                native.PrefixFraction(*args)


if __name__ == "__main__":
    unittest.main()
