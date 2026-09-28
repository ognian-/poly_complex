from itertools import product
import unittest
import sympy as s
from theory305_native import ONE, U, add, scale, generator, multiply, derivative, commutator, word_value, construct, matrix_checks


class NativeLaurentTests(unittest.TestCase):
    def test_both_inverse_orders(self):
        c, ci = generator('C'), generator('Cinv')
        self.assertEqual(multiply(c, ci, 5), ONE)
        self.assertEqual(multiply(ci, c, 5), ONE)
        self.assertEqual(word_value(['C', 'C', 'Cinv', 'Cinv'], 5), ONE)

    def test_inverse_derivative_relation(self):
        expected = scale(word_value(['Cinv', 'e', 'e', 'Cinv'], 5), 1/U)
        self.assertEqual(commutator(generator('s'), generator('Cinv'), 5), expected)
        self.assertEqual(derivative({('C', 'Cinv'): s.Integer(1)}, 5), {})
        self.assertEqual(derivative({('Cinv', 'C'): s.Integer(1)}, 5), {})

    def test_noncommuting_prefix_denominator(self):
        ci, e = generator('Cinv'), generator('e')
        self.assertNotEqual(multiply(ci, e, 5), multiply(e, ci, 5))

    def test_associativity(self):
        atoms = [generator(t) for t in ('C', 'Cinv', 'e', 's', 'u', 'uinv')]
        for a, b, c in product(atoms, repeat=3):
            self.assertEqual(multiply(multiply(a, b, 5), c, 5), multiply(a, multiply(b, c, 5), 5))
        a, b, c = [word_value(w, 5) for w in (['s', 's'], ['Cinv', 'e'], ['Cinv', 's'])]
        self.assertEqual(multiply(multiply(a, b, 5), c, 5), multiply(a, multiply(b, c, 5), 5))

    def test_precision(self):
        word = ['s', 's', 'Cinv', 'e', 'Cinv']
        top = word_value(word, 7)
        for p in range(1, 7):
            self.assertEqual(word_value(word, p), {k: v for k, v in top.items() if k[0].count('e') < p})

    def test_inherited_polynomial_subreceiver(self):
        from theory304_native import multiply as oldmul, generator as oldgen, ONE as oldone
        for word in product(('C', 'e', 's', 'u'), repeat=3):
            old = oldone
            for token in word:
                old = oldmul(old, oldgen(token), 5)
            self.assertEqual(word_value(word, 5), old)

    def test_actual_inverse_matrices(self):
        self.assertEqual(matrix_checks()['actual_inverse_word_comparisons'], 6)

    def test_diagonal_residual_after_laurent_localization(self):
        b, y1, y2, sm = s.symbols('b y1 y2 sm', nonzero=True)
        x, y = (y1-y2)/(b*y1*y2), sm/(y1*y2)
        residual = -1/U + U*(y1-b)*y + (y2-b)*x
        self.assertEqual(s.cancel(residual.subs({y1: b, y2: b})), -1/U)

    def test_guards(self):
        bad = [{'precision': True, 'terms': []}, {'precision': 0, 'terms': []},
               {'precision': 3, 'terms': [], 'extra': 1},
               {'precision': 3, 'terms': [{'coefficient': 1.0, 'word': []}]},
               {'precision': 3, 'terms': [{'coefficient': 1, 'word': ['sinv']}]},
               {'precision': 3, 'terms': [{'coefficient': 1, 'word': ['Y1-b-inverse']}]},
               {'precision': 3, 'terms': [{'coefficient': 1, 'word': ['Cinv']*13}]}]
        for value in bad:
            with self.assertRaises(ValueError):
                construct(value)

    def test_authority(self):
        out = construct({'precision': 3, 'terms': [{'coefficient': 1, 'word': ['Cinv']}]})
        for key in ('automatic_promotions', 'univariate_rational_extension_executed', 'full_native_A_section_obstruction'):
            self.assertFalse(out[key])


if __name__ == '__main__':
    unittest.main()
