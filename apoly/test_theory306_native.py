import unittest
from itertools import product
import sympy as s
from theory306_native import (X, U, ONE, generator, add, scale, multiply, derivative,
                             commutator, word_value, construct, matrix_checks, separate_denominators)


class RationalPrefixTests(unittest.TestCase):
    def test_actual_non_laurent_inverse_orders(self):
        q, qi = generator({'polynomial': [1, 0, 1]}), generator({'inverse': [1, 0, 1]})
        self.assertEqual(multiply(q, qi, 5), ONE)
        self.assertEqual(multiply(qi, q, 5), ONE)

    def test_divided_difference_curvature(self):
        qi, st = generator({'inverse': [1, 0, 1]}), generator('s')
        observed = commutator(st, qi, 5)
        expected = {(2, 0): (X[0]+X[2])/(U*(X[0]**2+1)*(X[2]**2+1))}
        self.assertEqual(add(observed, scale(expected, -1)), {})
        factors = separate_denominators(observed[(2, 0)], 2)[2]
        self.assertEqual({row['prefix'] for row in factors}, {'coefficient', 'X0', 'X2'})

    def test_inverse_derivative_both_orders(self):
        st = generator('s')
        for coefficients in ([1, 0, 1], [2, -1, 0, 1], [1, 1, 1, 1, 1]):
            q, qi = generator({'polynomial': list(coefficients)}), generator({'inverse': list(coefficients)})
            for a, b in ((q, qi), (qi, q)):
                lhs = add(multiply(commutator(st, a, 5), b, 5), multiply(a, commutator(st, b, 5), 5))
                self.assertEqual(lhs, {})

    def test_e_parity_and_native_curvature(self):
        e, u = generator('e'), generator('u')
        self.assertEqual(add(multiply(e, u, 5), multiply(u, e, 5)), {})
        self.assertEqual(commutator(generator('s'), generator('C'), 5), {(2, 0): -1/U})
        self.assertEqual(commutator(generator('s'), e, 5), {(1, 0): -U*X[0]})

    def test_associativity_with_rational_prefixes(self):
        values = [generator(token) for token in ('s', 'e', 'u', {'inverse': [1, 0, 1]})]
        for a, b, c in product(values, repeat=3):
            self.assertEqual(add(multiply(multiply(a, b, 4), c, 4),
                                 scale(multiply(a, multiply(b, c, 4), 4), -1)), {})

    def test_precision_compatibility(self):
        word = ['s', 's', {'inverse': [1, 0, 1]}, 'e']
        high = word_value(word, 5)
        for precision in (1, 2, 3, 4):
            self.assertEqual({k: v for k, v in high.items() if k[0] < precision}, word_value(word, precision))

    def test_independent_actual_native_matrices(self):
        self.assertEqual(matrix_checks()['words_checked'], 6)

    def test_mixed_denominators_and_arbitrary_strings_reject(self):
        for token in ({'inverse': 'X1-X0'}, {'mixed_inverse': [1, -1]}, '1/(C-e)',
                      {'inverse': [0]}, {'inverse': [1, 0]}, {'inverse': [0.5, 1]}):
            with self.assertRaises(ValueError):
                construct({'precision': 3, 'terms': [{'coefficient': 1, 'word': [token]}]})

    def test_parser_scope_and_flags(self):
        out = construct({'precision': 5, 'terms': [{'coefficient': 1, 'word': ['e', {'inverse': [1, 0, 1]}, 's']}]})
        self.assertTrue(out['univariate_rational_extension_executed'])
        self.assertFalse(out['mixed_denominator_inverses_admitted'])
        with self.assertRaises(ValueError):
            construct({'precision': True, 'terms': []})


if __name__ == '__main__':
    unittest.main()
