"""Finite arithmetic tests; they do not evaluate the native solid category."""

from dataclasses import replace
import unittest

from theory274_solid import LP, Matrix, ONE, ZERO, receipt, sample_lift


class RelationLiftTests(unittest.TestCase):
    def test_exact_orientation_and_identity(self):
        example = sample_lift(4, 7)
        self.assertTrue(all(example.verify().values()))
        self.assertEqual(example.sections, example.coefficients @ example.kernel_rows)
        self.assertEqual(example.kernel_rows @ example.relation, Matrix(((ZERO,),), 1))

    def test_empty_coordinate_set(self):
        example = sample_lift(0, 0)
        self.assertEqual(example.sections, Matrix((), 2))
        self.assertEqual(example.sections @ example.relation, Matrix((), 1))
        self.assertTrue(all(example.verify().values()))

    def test_wrong_kernel_is_rejected(self):
        example = sample_lift(2, 3)
        wrong = Matrix(((LP.monomial(1), ONE),), 2)
        hostile = replace(example, kernel_rows=wrong, sections=example.coefficients @ wrong)
        result = hostile.verify()
        self.assertTrue(result["factorization"])
        self.assertFalse(result["kernel_identity"])
        self.assertFalse(result["section_relation"])

    def test_wrong_factorization_is_rejected(self):
        example = sample_lift(2, 3)
        hostile = replace(example, coefficients=example.coefficients.shift(1))
        self.assertFalse(hostile.verify()["factorization"])
        self.assertTrue(hostile.verify()["kernel_identity"])

    def test_bound_is_checked_not_inferred(self):
        example = sample_lift(9, 1)
        result = replace(example, section_bound=8, relation_bound=1).verify()
        self.assertFalse(result["section_bound_clears_sections"])
        self.assertFalse(result["section_bound_clears_coefficients"])
        self.assertFalse(result["relation_bound_clears_matrix"])

    def test_shape_and_exactness_guards(self):
        with self.assertRaises(ValueError):
            Matrix(((ONE,),), 2)
        with self.assertRaises(TypeError):
            Matrix(((1.0,),), 1)
        with self.assertRaises(ValueError):
            Matrix(((ONE,),), 1) @ Matrix((), 1)
        with self.assertRaises(ValueError):
            replace(sample_lift(1, 2), coefficients=Matrix((), 1)).verify()
        for invalid in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                sample_lift(invalid, 1)
            with self.assertRaises(ValueError):
                replace(sample_lift(1, 1), relation_bound=invalid).verify()

    def test_integral_kernel_guard(self):
        example = sample_lift(1, 2)
        hostile = replace(
            example,
            kernel_rows=example.kernel_rows.shift(-2),
            coefficients=example.coefficients.shift(2),
        )
        result = hostile.verify()
        self.assertTrue(result["factorization"])
        self.assertTrue(result["kernel_identity"])
        self.assertFalse(result["kernel_rows_are_integral"])

    def test_receipt_retains_authority_boundaries(self):
        result = receipt()
        self.assertEqual(result["examples"], 16)
        self.assertEqual(result["identities_checked"], 112)
        self.assertEqual(result["automatic_promotions"], 0)
        for key in (
            "native_solid_category_evaluator",
            "formal_series_relation_solver",
            "infinite_index_enumerator",
            "finite_checks_prove_infinite_claims",
        ):
            self.assertFalse(result[key])


if __name__ == "__main__":
    unittest.main()
