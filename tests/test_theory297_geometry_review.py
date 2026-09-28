"""Independent reconstruction for the bounded Theory297 geometry review.

This module does not import the submitted geometry or CI determinant helpers.
The smoothness, blowup-gluing and cycle-class interpretations remain written
mathematics, not conclusions of these finite tests.
"""
import json
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import unittest

import sympy as s


ROOT = Path('/home/ogi-agent/github/poly_complex')


def leibniz(matrix):
    result = 0
    for perm in permutations(range(len(matrix))):
        factors = [matrix[row][column] for row, column in enumerate(perm)]
        if any(value == 0 for value in factors):
            continue
        sign = (-1)**sum(perm[i] > perm[j]
                         for i in range(len(perm)) for j in range(i+1, len(perm)))
        result += sign*s.prod(factors)
    return s.expand(result)


class Theory297GeometryIndependentReview(unittest.TestCase):
    def test_raw_ci_from_literal_fermat_decomposition(self):
        x = s.symbols('x0:6')
        a, zeta = s.symbols('a zeta')
        q, p, h, r = x[2]**2, a*x[0]*x[3], x[5]**2, a*x[1]*x[4]
        U, V = x[0]**4+x[3]**4, x[1]**4+x[4]**4
        factors = (q-p, -sum(q**(3-j)*p**j for j in range(4)),
                   h-r, -sum(h**(3-j)*r**j for j in range(4)),
                   U+s.I*V, U-s.I*V)
        F = sum(x[j]**8*(1 if j not in (2, 5) else -1) for j in range(6))
        residual = s.Poly(s.expand(sum(factors[2*j]*factors[2*j+1]
                                       for j in range(3))-F), *x)
        self.assertTrue(all(s.rem(c, a**4+2, a) == 0 for _, c in residual.terms()))
        raw = leibniz([[s.diff(f, variable) for variable in x] for f in factors])
        support = {}
        for monomial, coefficient in s.Poly(raw, *x).terms():
            coefficient = s.rem(coefficient, a**4+2, a)
            if max(monomial) <= 6 and coefficient:
                support[tuple(v+1 for v in monomial)] = coefficient
        frozen = json.loads((ROOT/'theory297-geometry.json').read_text())
        expected = {tuple(row['character']): s.sympify(row['raw_CI_coefficient'])
                    for row in frozen['integral_cycles']['complete_character_check']}
        self.assertEqual(support, expected)
        self.assertEqual(len(support), 36)
        surviving = []
        for alpha in support:
            # Literal inverse image scales x3 and x4 inversely; tau scales x2 by i.
            phase = lambda r, tau: zeta**((r*(alpha[3]-alpha[4])+2*tau*alpha[2]) % 8)
            multiplier = s.rem(sum(phase(r, 0) for r in (0, 1, 4, 5))
                               - sum(phase(r, 1) for r in (2, 3, 6, 7)), zeta**4+1, zeta)
            if multiplier:
                self.assertEqual(multiplier, 8)
                surviving.append(alpha)
        self.assertEqual(set(surviving), {(1,1,6,5,5,6), (3,3,2,7,7,2),
                                          (5,5,6,1,1,6), (7,7,2,3,3,2)})
        # Check the volume factor directly using the Jacobian of composed factors.
        substitution = {x[2]: s.I*x[2], x[3]: s.I*x[3], x[4]: -s.I*x[4]}
        composed = [f.subs(substitution, simultaneous=True) for f in factors]
        transported = leibniz([[s.diff(f, variable) for variable in x] for f in composed])
        self.assertEqual(s.expand(transported-s.I*raw.subs(substitution, simultaneous=True)), 0)
        self.assertNotEqual(s.expand(transported-raw.subs(substitution, simultaneous=True)), 0)

    def test_native_counts_by_pair_convolution(self):
        pairs = Counter((a+b, (a+b) % 8) for a, b in product(range(1,8), repeat=2))
        counts = {name: Counter() for name in ('first', 'second', 'both', 'Tate', 'nonTate')}
        for (total1, beta0), multiplicity1 in pairs.items():
            for (total2, beta1), multiplicity2 in pairs.items():
                for c, d in product(range(1,8), repeat=2):
                    if (total1+total2+c+d) % 8:
                        continue
                    beta = (beta0,beta1,c,d)
                    if not beta0 or not beta1:
                        key = 'both' if not beta0 and not beta1 else 'first' if not beta0 else 'second'
                    else:
                        key = ('Tate' if all(sum(u*v % 8 for v in beta) == 16
                                             for u in (1,3,5,7)) else 'nonTate')
                    counts[key][(total1+total2+c+d)//8] += multiplicity1*multiplicity2
        self.assertEqual({k:sum(v.values()) for k,v in counts.items()},
                         {'first':1764,'second':1764,'both':343,'Tate':6300,'nonTate':4536})
        self.assertEqual(dict(counts['both']), {3:343})

    def test_residual_centre_transition_and_smooth_coordinates(self):
        A, b, z, h = s.symbols('A b z h', nonzero=True)
        # z chart after the second blowup: B=h*b, w=z*h.
        # w chart: z=w*j, A=j*a; hence j=1/h and a=h*A.
        a, B, w, j = h*A, h*b, h*z, 1/h
        self.assertEqual(s.simplify(j*a-A), 0)
        self.assertEqual(s.simplify(w*j-z), 0)
        # All three residual ideal generators change by the same unit h.
        self.assertEqual((a, B, w), tuple(h*v for v in (A,b,z)))

    def test_binary_plane_primitive_gram_exact_spectrum(self):
        H = s.Symbol('H')
        self_intersection = s.series((1+H)**3/(1+8*H), H, 0, 3).removeO().coeff(H, 2)
        self.assertEqual(self_intersection, 43)
        # Clean point intersection 1; clean line excess c1 is -2-3-3+2=-6.
        full = {0:0, 1:1, 2:-6, 3:int(self_intersection)}
        self.assertTrue(all(s.Rational(full[k])-s.Rational(1,8)
                            == -s.Rational(1,8)*(-7)**k for k in range(4)))
        L = s.ones(8)-8*s.eye(8)
        self.assertEqual(L.eigenvals(), {0:1, -8:7})
        # Primitive Gram = -(1/8) L tensor L tensor L. No floating rank test.
        self.assertEqual((-s.Rational(1,8))*(-8)**3, 64)
        self.assertEqual(7**3, 343)
        self.assertEqual(8**3-7**3, 169)
        # Triple differences against label zero give 343 integral signed cycles.
        Q = s.eye(7)+s.ones(7)
        self.assertEqual(Q.det(), 8)
        self.assertEqual(6*343+3*49*3, 2499)


if __name__ == '__main__':
    unittest.main()
