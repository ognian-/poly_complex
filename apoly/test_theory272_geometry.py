"""Exact positive and hostile controls for the independent finite checker."""

from fractions import Fraction
import unittest

from theory272_geometry import (
    add, build, constant, double_cover_genus, endpoint_residuals, evaluate,
    gaussian_reduce, mellin_three_sheet_residuals, multiply, power,
    quadratic_difference_residuals, quotient_vertex_discrepancy, scale,
    signed_surface_terms, subtract, variable,
)


class Theory272GeometryTests(unittest.TestCase):
    def test_endpoint_substitutions_are_polynomial_identities(self):
        self.assertEqual(endpoint_residuals(), {"first_block": {}, "second_block": {}})

    def test_wrong_endpoint_sign_is_not_an_identity(self):
        x = variable("x")
        bad_residual = scale(8, multiply(x, power(subtract(x, constant(1)), 2)))
        self.assertTrue(bad_residual)
        self.assertNotEqual(evaluate(bad_residual, {"x": 2}), 0)

    def test_quotient_origin_is_excluded_by_separate_plane_equation(self):
        self.assertEqual(quotient_vertex_discrepancy(), Fraction(1, 4))

    def test_riemann_hurwitz_is_only_guarded_arithmetic(self):
        self.assertEqual(double_cover_genus(3, 4, 4), 9)
        self.assertEqual(double_cover_genus(0, 2, 0), 0)
        for bad in ((3, 4, 3), (-1, 4, 4), (True, 4, 4), (3, 4.0, 4), (0, 0, 0)):
            with self.assertRaises(ValueError):
                double_cover_genus(*bad)

    def test_signed_terms_are_labels_not_independence_or_cancellation(self):
        terms = signed_surface_terms()
        self.assertEqual(len(terms), 32)
        self.assertEqual(len({term["label"] for term in terms}), 32)
        self.assertEqual(sum(term["coefficient"] > 0 for term in terms), 16)
        self.assertEqual(sum(term["coefficient"] < 0 for term in terms), 16)
        # Scalar coefficient sum zero is not equality of the labelled cycles.
        self.assertEqual(sum(term["coefficient"] for term in terms), 0)

    def test_generic_quadratic_in_independent_formal_variables(self):
        self.assertEqual(quadratic_difference_residuals(), {"first": {}, "central": {}})

    def test_actual_sheet_step_uses_i_squared_minus_one(self):
        result = mellin_three_sheet_residuals()
        self.assertFalse(result["first"])
        self.assertFalse(result["central"])
        p, imaginary = variable("p"), variable("i")
        squared_step = power(scale(2, multiply(p, imaginary)), 2)
        self.assertNotEqual(squared_step, scale(-4, power(p, 2)))
        self.assertEqual(gaussian_reduce(squared_step), scale(-4, power(p, 2)))

    def test_reversed_orientation_and_erased_sheets_are_detectable(self):
        result = mellin_three_sheet_residuals()
        wrong_orientation = scale(-1, result["expected_first"])
        self.assertNotEqual(wrong_orientation, result["expected_first"])
        self.assertNotEqual(result["expected_central"], {})

    def test_sparse_ring_has_exact_distributivity_and_no_mutation(self):
        x, a, b = (variable(name) for name in ("x", "a", "b"))
        before = dict(x)
        self.assertEqual(multiply(x, add(a, b)), add(multiply(x, a), multiply(x, b)))
        self.assertEqual(x, before)
        self.assertEqual(gaussian_reduce(power(variable("i"), 4)), constant(1))
        self.assertEqual(evaluate(scale(Fraction(1, 2), x), {"x": Fraction(3, 7)}), Fraction(3, 14))

    def test_inexact_inputs_rejected(self):
        for bad in (True, False, 0.5, "1"):
            with self.assertRaises(ValueError):
                constant(bad)
        for bad in (-1, True, 1.0):
            with self.assertRaises(ValueError):
                power(variable("x"), bad)
        with self.assertRaises(ValueError):
            variable("unknown")
        with self.assertRaises(ValueError):
            evaluate(variable("x"), {})
        with self.assertRaises(ValueError):
            evaluate(variable("x"), {"x": 0.5})

    def test_receipt_has_honest_authority_boundary(self):
        result = build()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertFalse(result["analytic_integral_evaluated"])
        self.assertFalse(result["Abel_convergence_proved_by_code"])
        self.assertFalse(result["Gamma_nonvanishing_proved_by_code"])
        self.assertFalse(result["Chow_equivalence_evaluated"])
        self.assertFalse(result["signed_surface_count"]["independent_Chow_classes_inferred"])
        self.assertFalse(result["signed_surface_count"]["geometric_multiplicity_proved_by_code"])


if __name__ == "__main__":
    unittest.main()
