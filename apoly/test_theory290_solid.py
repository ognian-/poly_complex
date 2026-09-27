"""Independent exact tests for selected finite tables and honest source guards."""
from copy import deepcopy
from fractions import Fraction
import unittest

try:
    from . import theory290_search as check
    from . import theory290_solid as examples
except ImportError:
    import theory290_search as check
    import theory290_solid as examples


def decode(x):
    return tuple(Fraction(*v) for v in x)


class OrderTwoTests(unittest.TestCase):
    def test_polynomial_literal_full_table(self):
        r = check.check_filtered_extension(examples.polynomial_example())
        self.assertEqual(r["status"], "checked-filtered-algebra")
        for i in range(6):
            for j in range(6):
                self.assertEqual(decode(r["multiplication"][i][j]), tuple(Fraction(k == i+j) for k in range(6)))
        self.assertTrue(r["second_layer_equals_ideal_square"])

    def test_upper_triangular_literal_full_table(self):
        r = check.check_filtered_extension(examples.triangular_example())
        pairs = [(0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (0, 2)]
        self.assertTrue(r["noncentral_first_layer"])
        for i, (a, b) in enumerate(pairs):
            for j, (c, d) in enumerate(pairs):
                expected = tuple(Fraction(b == c and (a, d) == pair) for pair in pairs)
                self.assertEqual(decode(r["multiplication"][i][j]), expected)

    def test_naive_actions_have_exact_mixed_obstruction(self):
        value = examples.polynomial_example()
        value["left_correction"] = examples.sq._encode(examples._zero_table(2, 2, 2))
        value["right_correction"] = examples.sq._encode(examples._zero_table(2, 2, 2))
        r = check.solve_second_cocycle(value)
        self.assertEqual(r["status"], "mixed-shape-obstruction")
        self.assertEqual(r["first_associator"]["shape"], ["H", "H", "J"])
        self.assertTrue(r["second_cocycle_cannot_repair"])

    def test_nonintegrable_cocycle_dual_certificate(self):
        r = check.solve_second_cocycle(examples.obstructed_deformation_example())
        self.assertEqual(r["status"], "linear-obstruction")
        matrix = [decode(row) for row in r["coefficient_matrix"]]
        y, rhs = decode(r["dual_obstruction"]), decode(r["rhs"])
        self.assertTrue(all(sum(y[i] * row[j] for i, row in enumerate(matrix)) == 0 for j in range(len(matrix[0]))))
        self.assertEqual(sum(a*b for a, b in zip(y, rhs)), 1)

    def test_normalized_second_cocycle_repair(self):
        value = examples.triangular_example()
        a, b = [1, -1, 0], [1, -1, 0]
        value["second_cocycle"] = [[[[a[i] * b[j], 1]] for j in range(3)] for i in range(3)]
        self.assertEqual(check.check_filtered_extension(value)["status"], "obstructed")
        r = check.solve_second_cocycle(value)
        self.assertEqual(r["status"], "solvable")
        self.assertEqual(r["execution_status"], "checked-filtered-algebra")
        value["second_cocycle"] = r["second_cocycle"]
        self.assertEqual(check.check_filtered_extension(value)["status"], "checked-filtered-algebra")

    def test_native_finite_Q_separator(self):
        value = examples.polynomial_example()
        value["source_scope"]["kind"] = "native-E1"
        with self.assertRaisesRegex(ValueError, "finite-Q-native-separator"):
            check.check_filtered_extension(value)

    def test_wrong_variance_rejects(self):
        value = examples.triangular_example()
        value["right_order"] = "same"
        with self.assertRaisesRegex(ValueError, "right-variance"):
            check.check_filtered_extension(value)

    def test_wrong_coefficient_rejects(self):
        value = examples.polynomial_example()
        value["coefficient"] = "Q2"
        with self.assertRaisesRegex(ValueError, "coefficient"):
            check.check_filtered_extension(value)

    def test_phantom_second_layer_rejects(self):
        value = examples.polynomial_example()
        value["ideal_product"] = examples.sq._encode(examples._zero_table(2, 2, 2))
        with self.assertRaisesRegex(ValueError, "ideal-adic-surjectivity"):
            check.check_filtered_extension(value)

    def test_wrong_balancing_is_associator_not_implicit_quotient(self):
        value = examples.triangular_example()
        value["ideal_product"][1][0][0] = [1, 1]
        r = check.check_filtered_extension(value)
        self.assertEqual(r["status"], "obstructed")
        self.assertNotIn("multiplication", r)

    def test_source_bound_digest_and_no_mutation(self):
        value = examples.polynomial_example()
        old = deepcopy(value)
        r = check.check_filtered_extension(value)
        self.assertEqual(value, old)
        value["source_scope"]["source_id"] += "-changed"
        new = check.check_filtered_extension(value)
        self.assertNotEqual(new["input_sha256"], r["input_sha256"])
        self.assertFalse(new["native_adapter"])

    def test_right_regular_unit_detection(self):
        value = examples.triangular_example()
        value["side"] = "right"
        r = check.check_filtered_extension(value)
        self.assertEqual(r["regular_unit_image"], value["element"])

    def test_literal_scalar_and_unknown_field_guards(self):
        value = examples.polynomial_example()
        value["element"][0] = [2, 2]
        with self.assertRaisesRegex(ValueError, "scalar-normal-form"):
            check.check_filtered_extension(value)
        value = examples.polynomial_example()
        value["claimed_native_proof"] = True
        with self.assertRaisesRegex(ValueError, "strict-fields"):
            check.check_filtered_extension(value)

    def test_first_order_invalid_cocycle_rejects(self):
        value = examples.polynomial_example()
        value["first_cocycle"][0][1][0] = [1, 1]
        with self.assertRaisesRegex(ValueError, "cocycle-"):
            check.check_filtered_extension(value)


if __name__ == "__main__":
    unittest.main()
