"""Independent Theory298 geometry controls; no submitted helper imported.

Finite checks do not prove the inherited integral generator/comparison theorem,
Lefschetz statements, or the relative smooth-projective formalism.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
import unittest

import sympy as s
from sympy.matrices.normalforms import smith_normal_form


class IndependentGeometryReview(unittest.TestCase):
    def test_absolute_plane_coefficient_from_raw_factors(self):
        eta = s.Symbol("eta")
        modulus = eta**8 + 1
        red = lambda expression: s.rem(s.expand(expression), modulus, eta)
        power = lambda n: red(eta**(n % 16))
        sine = {a: red((power(a)-power(-a))*power(-4)/2)
                for a in range(1, 8)}
        inverse_sine = {a: s.invert(v, modulus, eta) for a, v in sine.items()}
        zfactor = {a: red(1-power(2*a)) for a in range(8)}
        pair = {a: red(zfactor[a]*zfactor[8-a]*inverse_sine[a])
                for a in range(1, 8)}
        for a, b, c in product(range(1, 8), repeat=3):
            # Raw determinant (-512 eta^(24-a-b-c)), standard-volume
            # period (eta^c prod/(8^6 sin a sin b)), and Betti factor -1/4.
            actual = red(128*power(24-a-b)*pair[a]*pair[b]*zfactor[c]/8**6)
            expected = red(zfactor[8-a]*zfactor[8-b]*zfactor[c]/512)
            self.assertEqual(actual, expected)
        # This signed value distinguishes the inherited orientation from its
        # negative, unlike a Gram/norm check alone.
        def fourier(sign, label):
            return red(sum(zfactor[(sign*a) % 8]*power(-2*a*label)
                           for a in range(1, 8))/8)
        self.assertEqual([fourier(-1, l) for l in range(8)],
                         [1, 0, 0, 0, 0, 0, 0, -1])
        self.assertEqual([fourier(1, l) for l in range(8)],
                         [1, -1, 0, 0, 0, 0, 0, 0])

    def test_integral_augmentation_and_primitive_gluing(self):
        # F=Z^8/Z(1,...,1), represented using e0,...,e6; e7=-sum ei.
        augmentation_image = s.eye(7)+s.ones(7)
        smith = smith_normal_form(augmentation_image, domain=s.ZZ)
        self.assertEqual(sorted(abs(smith[i, i]) for i in range(7)),
                         [1, 1, 1, 1, 1, 1, 8])
        basis = s.eye(7)
        for j in range(6):
            basis[6, j] = -1
        self.assertEqual(basis.det(), 1)
        self.assertEqual(list(s.ones(1, 7)*basis), [0]*6+[1])
        transverse_counts = Counter(sum(label == 6 for label in row)
                                    for row in product(range(7), repeat=3))
        self.assertEqual(transverse_counts, {0: 216, 1: 108, 2: 18, 3: 1})
        # D has factors 8^k in this basis. K changes only t tensor t tensor t
        # to 8 times itself, so its factor512 becomes64.
        quotient = Counter({8: transverse_counts[1],
                            64: transverse_counts[2]+transverse_counts[3]})
        self.assertEqual(quotient, {8: 108, 64: 19})
        self.assertEqual(3*quotient[8]+6*quotient[64], 438)
        for matches in range(4):
            gram = Fraction(-(-7)**matches, 8)
            self.assertEqual((gram+Fraction(1, 8)).denominator, 1)
        self.assertNotEqual(Fraction(-1, 8).denominator, 1)
        self.assertEqual((8*Fraction(-1, 8)).denominator, 1)

    def test_literal_elliptic_maps_and_differential_characters(self):
        x, y, z, parameter = s.symbols("x y z parameter")
        fermat = x**8+y**8+parameter*x**4*y**4-z**8
        for first, second in ((x, y), (y, x)):
            identity = ((first**4+parameter*second**4/2)**2
                        +(1-parameter**2/4)*second**8-z**8)
            self.assertEqual(s.expand(identity-fermat), 0)
        # On y=1 at s=0: dz/dx=x^7/z^7. These are literal dU/V pullbacks.
        relation = z**8-x**8-1
        derivative1 = -2*x**3/z**6
        derivative2 = 2*x*z**2-2*x**9/z**6
        self.assertEqual(s.expand(derivative1+2*x**3/z**6), 0)
        self.assertEqual(s.rem(s.expand((derivative2-2*x/z**6)*z**6),
                               relation, z), 0)
        holomorphic = {(4, 2, 2), (2, 4, 2)}
        self.assertEqual({character[2] for character in holomorphic}, {2})
        self.assertEqual({character[0] % 4 for character in holomorphic}, {0, 2})

    def test_quartic_correspondence_and_full_source_target_count(self):
        x, y, z, u, v, w = s.symbols("x y z u v w")
        mapped = (x*w)**4+(y*w)**4-(z*u)**4-(z*v)**4
        self.assertEqual(s.expand(mapped-w**4*(x**4+y**4-z**4)
                                  +z**4*(u**4+v**4-w**4)), 0)
        # Surface holomorphic character pulls back by chi to (1,1,2)^2.
        surface_hol = (1, 1, 1, 1)
        self.assertEqual((surface_hol[0], surface_hol[1],
                          (surface_hol[2]+surface_hol[3]) % 4), (1, 1, 2))
        surface = [b for b in product(range(1, 8), repeat=4) if sum(b) % 8 == 0]
        self.assertEqual(len(surface), 301)
        pair_count = {total: sum((a+b) % 8 == total
                                for a, b in product(range(1, 8), repeat=2))
                      for total in range(1, 8)}
        self.assertEqual(set(pair_count.values()), {6})
        self.assertEqual(sum(pair_count[b[0]]*pair_count[b[1]] for b in surface),
                         10836)
        curve_hol = [(4, 2, 2), (2, 4, 2)]
        curve = curve_hol+[tuple(-a % 8 for a in line) for line in curve_hol]
        receiver = []
        for beta in ((2, 2, 2, 2), (6, 6, 6, 6)):
            for left, right in product(curve, repeat=2):
                if (left[2]+beta[0]) % 8 or (right[2]+beta[1]) % 8:
                    continue
                receiver.append((left[0], left[1], beta[2], right[0], right[1], beta[3]))
        self.assertEqual(len(set(receiver)), 8)
        self.assertTrue(all(sum(a) == 24 for a in receiver))
        self.assertTrue(all(tuple(unit*x % 8 for x in a) in receiver
                            for a in receiver for unit in (1, 3, 5, 7)))

    def test_graph_mixed_class_koszul_sign_and_projected_support(self):
        lam, barlam, norm = s.symbols("lambda barlambda S", nonzero=True)
        # e_s, bare_s, e_t, bare_t is the positive tensor-product order.
        def wedge(left, right):
            values = left+right
            if len(set(values)) != len(values):
                return 0
            inversions = sum(values[i] > values[j] for i in range(len(values))
                             for j in range(i+1, len(values)))
            return (-1)**inversions
        terms = {(0, 3): -lam/norm, (1, 2): barlam/norm}
        pair = lambda test: s.expand(sum(value*wedge(indices, test)*norm**2
                                         for indices, value in terms.items()))
        self.assertEqual(pair((0, 3)), barlam*norm)
        self.assertEqual(pair((1, 2)), -lam*norm)
        square = sum(a*b*wedge(i, j)*norm**2
                     for i, a in terms.items() for j, b in terms.items())
        self.assertEqual(s.expand(square), -2*lam*barlam)
        U, V = (1, 1, 6), (3, 3, 2)
        barU, barV = tuple(-a % 8 for a in U), tuple(-a % 8 for a in V)
        surviving = []
        for left, right in list(product((U, V), (barU, barV))) + list(product((barU, barV), (U, V))):
            if (left[2]+2) % 8 == (right[2]+2) % 8 == 0:
                surviving.append((left, right))
        self.assertEqual(set(surviving), {(U, barV), (barV, U)})
        for left, right in surviving:
            self.assertEqual(left[0], left[1])
            self.assertTrue(any(right[:2] == ((-n) % 8, (-n) % 8)
                                and 2*n % 8 == 6 for n in (1, 3, 5, 7)))
        for m in (1, 2):
            self.assertNotEqual(m*m+2, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
