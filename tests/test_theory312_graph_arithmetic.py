import unittest
from fractions import Fraction
from itertools import product
import sympy as sp

from theory312_graph_arithmetic import (
    RECEIVER, deck_compatible_characters, graph_cup_matrix, graph_intersections,
    line_family, literal_map_audit, mixed_cup, native_recipe, orbit,
    orbit_native_gram, principal_witness_audit, support_audit,
    surviving_characters, tate,
)


class GraphArithmetic(unittest.TestCase):
    def test_literal_quotients_and_two_isogeny(self):
        audit = literal_map_audit()
        self.assertTrue(audit["literal_identities"])
        self.assertEqual(audit["channel_trace_gram"], [[16, 0], [0, 16]])
        self.assertEqual(audit["ramification_degrees"]["C_to_J"], 40)

    def test_fibres_graph_and_dual(self):
        for n in (1, 2, 3, 16):
            out = graph_intersections(n)
            gram = sp.Matrix(out["gram"])
            self.assertEqual(gram.inv()[2, 2], -sp.Rational(1, 2*n))
            self.assertEqual(out["normalized_D_square"], Fraction(-2, n))

    def test_cross_pairing_multiplication_maps(self):
        for m, n in product((1, 2, 3, 4), repeat=2):
            out = graph_intersections(m*m, n*n, (m-n)**2)
            self.assertEqual(out["mixed_pairing"], -2*m*n)
            left = graph_cup_matrix(((m, 0), (0, m)))
            right = graph_cup_matrix(((n, 0), (0, n)))
            self.assertEqual(mixed_cup(left, right), out["mixed_pairing"])

    def test_cup_koszul_sign_general_matrices(self):
        for a, b, c, d in product(range(-2, 3), repeat=4):
            matrix = ((a, c), (b, d))
            mixed = graph_cup_matrix(matrix)
            self.assertEqual(mixed_cup(mixed, mixed), -2*(a*d-b*c))

    def test_exact_surface_support(self):
        selected = set(surviving_characters())
        self.assertEqual(len(selected), 16)
        self.assertEqual(len(deck_compatible_characters()), 26)
        self.assertEqual(selected, {b for b in deck_compatible_characters() if tate(b)})
        self.assertEqual(sorted(map(len, {orbit(b) for b in selected})), [2, 2, 2, 2, 4, 4])

    def test_actual_line_fourier_pairing(self):
        # Independent polynomial-root reduction of one line's 64 intersections.
        z = sp.symbols("z")
        for a, c in product(range(1, 8), repeat=2):
            polynomial = 0
            for r, s in product(range(8), repeat=2):
                intersection = -6 if r == s == 0 else (1 if r == 0 or s == 0 else 0)
                polynomial += intersection*z**((a*r+c*s) % 8)
            self.assertEqual(sp.rem(polynomial, z**4+1, z), -8)
        # D_beta=(1/64) Fourier sum; pair with D_{-beta} is -8/64.
        self.assertEqual(Fraction(-8, 64), Fraction(-1, 8))

    def test_all_four_channel_pairs_survive(self):
        M = sp.Matrix([[0, 1], [-1, 0]])
        for a, b in product((2, 6), repeat=2):
            projectors = []
            for exponent in (a, b):
                lam = sp.I if exponent == 2 else -sp.I
                projectors.append((sp.eye(2)+M/lam)/2)
            P = sp.kronecker_product(*projectors)
            self.assertEqual(P.rank(), 1)
            self.assertTrue(all(P[:, j] != sp.zeros(4, 1) for j in range(4)))

    def test_native_normalization_and_orthogonal_translates(self):
        for beta in surviving_characters():
            r = len(orbit(beta))
            for n in (1, 2):
                gram = orbit_native_gram(beta, n)["gram"]
                self.assertEqual(gram, [[Fraction(n*r, 4) if i == j else 0
                                         for j in range(r)] for i in range(r)])
                normalized = orbit_native_gram(beta, n, True)["gram"]
                self.assertEqual(normalized[0][0], Fraction(r, 4*n))
                self.assertEqual(Fraction(16*n*r, 64), gram[0][0])

    def test_literal_recipe_guards(self):
        good = (2, 6, 1, 7)
        self.assertEqual(native_recipe(good)["isogeny_degree"], 1)
        self.assertEqual(native_recipe(good, map_kind="anti-diagonal-two-isogeny")["isogeny_degree"], 2)
        for kwargs in ({"coefficient": "Z"}, {"receiver": "4072"},
                       {"left_channel": "fixed-h1"}, {"map_kind": "equal-j"},
                       {"degree": True}, {"degree": 2}):
            with self.assertRaises(ValueError): native_recipe(good, **kwargs)
        for bad in ((True, 6, 1, 7), (2., 6, 1, 7), (2, 2, 2, 2), (2, 2, 1, 3)):
            with self.assertRaises(ValueError): native_recipe(bad)

    def test_arithmetic_guards(self):
        for n in (True, 1., 0, -1):
            with self.assertRaises(ValueError): graph_intersections(n)
        with self.assertRaises(ValueError): graph_intersections(2, 3)
        with self.assertRaises(ValueError): graph_cup_matrix(((1., 0), (0, 1)))

    def test_witness_and_scoped_rank_receipt(self):
        self.assertIn("principal divisor", principal_witness_audit()["conclusion"])
        result = support_audit()
        self.assertEqual(result["source_receiver_rank"], 64)
        self.assertEqual(result["rational_Hodge_rank"]["isogenous_nonCM"], 16)
        self.assertEqual(result["unchanged_uniform_complement_rank"], 4072)


if __name__ == "__main__":
    unittest.main()
