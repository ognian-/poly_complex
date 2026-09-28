"""Exact and hostile companions for the completed native free-word lane."""
from fractions import Fraction
import itertools
import unittest

from apoly import theory302_native as native


X = {"op": "generator", "index": 0}
Y = {"op": "generator", "index": 1}


class Theory302NativeTests(unittest.TestCase):
    def test_exact_noncommutative_order(self):
        xy = native.compile_expression({"op": "mul", "args": [X, Y]}, 4)
        yx = native.compile_expression({"op": "mul", "args": [Y, X]}, 4)
        self.assertNotEqual(xy, yx)
        self.assertEqual(xy.terms, (((0, 1), Fraction(1)),))
        self.assertEqual(xy.add(yx.neg()).truncate(2).terms, ())
        self.assertEqual(len(xy.add(yx.neg()).truncate(3).terms), 2)

    def test_geometric_inverse_both_orders_and_precisions(self):
        q = {"op": "add", "args": [X, {"op": "mul", "args": [Y, X]}]}
        inverse = {"op": "inverse_one_minus", "arg": q}
        top = native.compile_expression(inverse, 9)
        for precision in range(1, 10):
            jet = native.compile_expression(q, precision)
            inv = native.compile_expression(inverse, precision)
            unit = native.WordJet.scalar(precision, 1)
            self.assertEqual(top.truncate(precision), inv)
            self.assertEqual(unit.add(jet.neg()).mul(inv), unit)
            self.assertEqual(inv.mul(unit.add(jet.neg())), unit)

    def test_inverse_independent_word_recursion(self):
        # Coefficients solve c(w)=sum_{w=a b} q(a)c(b), not a power sum.
        q_terms = {(0,): Fraction(1, 2), (1,): Fraction(-2), (1, 0): Fraction(3)}
        q = native.WordJet(8, tuple(q_terms.items()))
        got = dict(q.inverse_one_minus().terms)
        expected = {(): Fraction(1)}
        for degree in range(1, 8):
            for word in itertools.product((0, 1), repeat=degree):
                coefficient = sum((c*expected.get(word[len(prefix):], Fraction(0))
                                   for prefix, c in q_terms.items()
                                   if word[:len(prefix)] == prefix), Fraction(0))
                if coefficient:
                    expected[word] = coefficient
        self.assertEqual(got, expected)

    def test_associativity_and_quotient_functoriality(self):
        a = native.compile_expression({"op": "add", "args": [X, Y]}, 7)
        b = native.compile_expression({"op": "inverse_one_minus", "arg": X}, 7)
        c = native.compile_expression({"op": "mul", "args": [Y, X]}, 7)
        self.assertEqual(a.mul(b).mul(c), a.mul(b.mul(c)))
        for precision in range(1, 8):
            self.assertEqual(a.mul(b).truncate(precision),
                             a.truncate(precision).mul(b.truncate(precision)))
            self.assertEqual(a.add(b).truncate(precision),
                             a.truncate(precision).add(b.truncate(precision)))

    def test_nested_formal_inverse_and_native_packet(self):
        # q=x*(1-y)^-1 has zero augmentation and defines a valid nested inverse.
        q = {"op": "mul", "args": [X, {"op": "inverse_one_minus", "arg": Y}]}
        expression = {"op": "inverse_one_minus", "arg": q}
        packet = native.construct({"precision": 6, "expression": expression})
        self.assertEqual(packet["terms"][0], {"word": [], "coefficient": "1"})
        self.assertEqual(packet["automatic_promotions"], 0)
        self.assertFalse(packet["native_filtered_K_section"])
        self.assertFalse(packet["solid_realization"])
        self.assertFalse(packet["infinite_homogeneous_support_allowed"])

    def test_finite_per_degree_not_fixed_alphabet_globally(self):
        # Compatible finite jets of sum_d x_d^d: new generators may appear
        # at successive degrees, although each degree remains finite.
        previous = native.WordJet(1)
        for precision in range(2, 10):
            jet = native.WordJet(precision, tuple(((d,)*d, Fraction(1))
                                                  for d in range(1, precision)))
            self.assertEqual(jet.truncate(precision-1), previous)
            previous = jet

    def test_exact_zero_augmentation_guard(self):
        for constant in (1, -1, "1/2"):
            expression = {"op": "inverse_one_minus",
                          "arg": {"op": "const", "value": constant}}
            with self.assertRaises(ValueError):
                native.compile_expression(expression, 4)
        cancelled = {"op": "add", "args": [
            {"op": "const", "value": 1}, {"op": "const", "value": -1}, X]}
        self.assertEqual(native.compile_expression({"op": "inverse_one_minus", "arg": cancelled}, 5),
                         native.compile_expression({"op": "inverse_one_minus", "arg": X}, 5))

    def test_reject_infinite_support_casts_and_wrong_coefficients(self):
        bad = [{"op": "infinite_sum", "indices": "N", "body": X},
               {"op": "commutative_cast", "arg": X},
               {"op": "K_coefficient", "value": "s"},
               {"op": "solid_completion", "arg": X},
               {"op": "generator", "index": True},
               {"op": "generator", "index": 17},
               {"op": "generator", "index": -1},
               {"op": "const", "value": 0.5},
               {"op": "const", "value": True},
               {"op": "const", "value": "1/0"},
               {"op": "const", "value": "__import__('os')"},
               {"op": "const", "value": "1000001"},
               {"op": "generator", "index": 0, "commuting": True}]
        for expression in bad:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    native.compile_expression(expression, 4)

    def test_precision_and_literal_finiteness_guards(self):
        for precision in (0, 10, True, 2.0, "2"):
            with self.assertRaises(ValueError):
                native.compile_expression(X, precision)
        with self.assertRaises(ValueError):
            native.WordJet(3, iter([((0,), Fraction(1))]))
        with self.assertRaises(ValueError):
            native.WordJet(3, (((0, 1, 2), Fraction(1)),))
        with self.assertRaises(ValueError):
            native.WordJet(3).truncate(4)
        with self.assertRaises(ValueError):
            native.WordJet(3).add(native.WordJet(4))
        for coefficient in (True, 0.5, "1/2"):
            with self.assertRaises(ValueError):
                native.WordJet.scalar(3, coefficient)
        with self.assertRaises(ValueError):
            native.construct({"precision": 3, "expression": X, "coefficient_field": "H"})

    def test_companion_receipt(self):
        result = native.checks()
        self.assertEqual(result["precision_compatibility_checks"], 9)
        self.assertFalse(result["analytic_or_solid_completion"])


if __name__ == "__main__":
    unittest.main()
