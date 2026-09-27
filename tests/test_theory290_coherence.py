"""Exact independent identities and hostile controls for Theory290."""
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
from theory290_coherence import (
    Cochain, Form, associator, barycentric, build_report, cochain_basis,
    conic_cycle_assembly, constant, coordinate, dupont, form_basis,
    integrate_standard_simplex, integration, lattice_membership, m2, m3,
    m3_differential, monomial_form, rank_one_saturation, rational, rational_solve,
    shuffle_residual, simplex_cochain_pullback, simplex_form_pullback,
    smith_entries, vertex_homotopy, whitney,
)


class RationalPolynomialForms(unittest.TestCase):
    def test_interval_closed_formula_in_all_tested_degrees(self):
        # Independent antiderivative formula, not a re-execution of H itself.
        for k in range(16):
            f = monomial_form(1, (k,), (0,))
            expected = (monomial_form(1, (k+1,))-coordinate(1, 0)).scale(Q(1, k+1))
            self.assertEqual(dupont(f), expected)
            self.assertEqual(integration(f).values, (Q(1, k+1),))

    def test_triangle_integral_and_stokes(self):
        dxdy = monomial_form(2, (0, 0), (0, 1))
        self.assertEqual(integrate_standard_simplex(dxdy), Q(1, 2))
        xdy = monomial_form(2, (1, 0), (1,))
        self.assertEqual(integration(xdy).values, (0, 0, Q(1, 2)))
        self.assertEqual(integration(xdy).d().values, (Q(1, 2),))
        self.assertEqual(integration(xdy.d()), integration(xdy).d())
        self.assertEqual(integrate_standard_simplex(monomial_form(2, (2, 1), (0, 1))), Q(1, 60))

    def test_triangle_contraction_independent_polynomial_witness(self):
        # H(y dx dy) = (y-y²)/3 dx + xy/3 dy.
        f = monomial_form(2, (0, 1), (0, 1))
        expected = (monomial_form(2, (0, 1), (0,))
                    -monomial_form(2, (0, 2), (0,))
                    +monomial_form(2, (1, 1), (1,))).scale(Q(1, 3))
        self.assertEqual(dupont(f), expected)
        self.assertEqual(expected.d(), f-whitney(integration(f)))
        naive = Form(2, 1, {})
        for i, weight in enumerate(barycentric(2)):
            naive = naive+weight*vertex_homotopy(f, i)
        self.assertEqual(naive.scale(2), expected)
        self.assertNotEqual(naive.d(), f-whitney(integration(f)))

    def test_face_and_orientation_naturality(self):
        # All three oriented triangle edges and their reversals; nontrivial
        # edge restrictions cannot be inferred from a single simplex rank.
        checks = 0
        for vertex_map in ((0, 1), (0, 2), (1, 2), (1, 0), (2, 0), (2, 1)):
            for f in form_basis(2, 2):
                pull = simplex_form_pullback(f, vertex_map)
                self.assertEqual(integration(pull), simplex_cochain_pullback(integration(f), vertex_map))
                self.assertEqual(dupont(pull), simplex_form_pullback(dupont(f), vertex_map))
                checks += 1
            for a in cochain_basis(2):
                self.assertEqual(whitney(simplex_cochain_pullback(a, vertex_map)),
                                 simplex_form_pullback(whitney(a), vertex_map))
        self.assertEqual(checks, 144)

    def test_duplicate_vertices_are_degenerate_not_new_cells(self):
        edge = cochain_basis(1)[-1]
        self.assertEqual(simplex_cochain_pullback(edge, (0, 0)).values, (0,))
        self.assertTrue(simplex_form_pullback(whitney(edge), (0, 0)).is_zero())
        e0 = cochain_basis(1)[0]
        self.assertEqual(simplex_cochain_pullback(e0, (0, 0)).values, (1, 1))


class CommutativeTransfer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = build_report()

    def test_complete_bases_and_frozen_report(self):
        for n, triples in ((1, 27), (2, 343)):
            check = self.report["simplex_checks"][str(n)]
            self.assertEqual(check["checks"]["m3_associator"], triples)
            self.assertEqual(check["checks"]["m3_shuffle_12"], triples)
            self.assertEqual(check["checks"]["m3_shuffle_21"], triples)
            self.assertEqual(check["failures"], 0)
        saved = Path(__file__).resolve().parents[1]/"theory290-coherence.json"
        if saved.exists():
            self.assertEqual(json.loads(saved.read_text()), self.report)

    def test_fractional_product_and_nontrivial_homotopy(self):
        e0, e1, edge = cochain_basis(1)
        self.assertEqual(m2(e0, edge).values, (Q(1, 2),))
        self.assertEqual(associator(e0, e0, edge).values, (Q(1, 4),))
        self.assertEqual(m3(e0, edge, edge).values, (-Q(1, 12),))
        self.assertEqual(m3(e1, edge, edge).values, (Q(1, 12),))
        self.assertEqual(m3(edge, e1, edge).values, (Q(1, 6),))
        self.assertEqual(m3(edge, edge, e1).values, (Q(1, 12),))

    def test_strict_units(self):
        for n in (1, 2):
            unit = Cochain(n, 0, (1,)*(n+1))
            for a in cochain_basis(n):
                self.assertEqual(m2(unit, a), a)
                self.assertEqual(m2(a, unit), a)
            for a, b in product(cochain_basis(n), repeat=2):
                self.assertTrue(m3(unit, a, b).is_zero())
                self.assertTrue(m3(a, unit, b).is_zero())
                self.assertTrue(m3(a, b, unit).is_zero())

    def test_koszul_sign_omission_is_detected(self):
        def wrong(a, b, c):
            wa, wb, wc = whitney(a), whitney(b), whitney(c)
            return integration((dupont(wa*wb)*wc).scale(-1)+wa*dupont(wb*wc))
        e0, _, edge = cochain_basis(1)
        bad = (wrong(e0, e0, edge).d()+wrong(e0.d(), e0, edge)
               +wrong(e0, e0.d(), edge)+wrong(e0, e0, edge.d()))
        self.assertEqual(bad.values, (Q(1, 12),))
        self.assertNotEqual(bad, associator(e0, e0, edge))

    def test_dense_inputs_not_only_basis_vectors(self):
        a = Cochain(2, 0, (Q(2, 3), -1, 4))
        b = Cochain(2, 1, (2, Q(3, 7), -5))
        c = Cochain(2, 1, (-1, 3, Q(2, 5)))
        self.assertEqual(m3_differential(a, b, c), associator(a, b, c))
        self.assertTrue(shuffle_residual(a, b, c, 1).is_zero())
        self.assertTrue(shuffle_residual(a, b, c, 2).is_zero())


class CycleCoefficientAssembly(unittest.TestCase):
    def test_smith_and_true_integral_membership(self):
        self.assertEqual(smith_entries([[2, 0], [0, 3]]), (1, 6))
        self.assertEqual(smith_entries([[-1, 1, 0], [-1, 0, 1], [0, -1, 1]]), (1, 1))
        self.assertEqual(lattice_membership([[2, 0], [0, 3]], [1, 1])["target_order_mod_image"], 6)
        self.assertFalse(lattice_membership([[2, 0], [0, 3]], [1, 1])["integral_image"])
        self.assertTrue(lattice_membership([[2, 3]], [1])["integral_image"])
        # A denominator in the chosen Gaussian lift does not rule out Bezout.
        self.assertEqual(rational_solve([[2, 3]], [1]), (Q(1, 2), 0))
        self.assertEqual(-1*2+1*3, 1)
        self.assertFalse(lattice_membership([[1], [0]], [0, 1])["rational_image"])
        self.assertTrue(lattice_membership([[0]], [0])["integral_image"])
        self.assertFalse(lattice_membership([[0]], [1])["integral_image"])

    def test_actual_projective_conic_receiver(self):
        result = conic_cycle_assembly()
        self.assertEqual(result["cycle_class_matrix_in_line_basis"], [[2]])
        self.assertEqual(result["lattice"]["rational_lift"], ["1/2"])
        self.assertEqual(result["lattice"]["target_order_mod_image"], 2)
        self.assertEqual(result["expanded_cycle_palette"]["target_order_mod_image"], 1)

    def test_exact_input_and_scope_guards(self):
        for value in (True, 0.5, "1/0", "garbage"):
            with self.assertRaises(ValueError):
                rational(value)
        for matrix, target in (([[1, 0], [1]], [1, 2]), ([[1]], [1, 2]), ([[True]], [1])):
            with self.assertRaises(ValueError):
                rational_solve(matrix, target)
        with self.assertRaises(ValueError):
            Cochain(3, 0, (1, 2, 3, 4))
        with self.assertRaises(ValueError):
            dupont(monomial_form(3, (1, 0, 0)))
        with self.assertRaises(ValueError):
            smith_entries([[1]*7])
        with self.assertRaises(ValueError):
            Form(2, 1, {((0, 0), (2,)): 1})


if __name__ == "__main__":
    unittest.main()
