import unittest
from apoly.theory291_solid import native_zigzag_guard, second_layer_audit, zigzag_audit


class NativeZigzagTests(unittest.TestCase):
    def test_second_layer(self):
        result = second_layer_audit()
        self.assertTrue(all(result["all_four_associativity_shapes"].values()))

    def test_orders(self):
        for n in range(1, 5):
            self.assertEqual(zigzag_audit(n)["ideal_support_longest_path"], n)

    def test_native_coefficient_guard(self):
        with self.assertRaises(ValueError):
            native_zigzag_guard("Q", "actual-alternating-field-embeddings", True)
        with self.assertRaises(ValueError):
            native_zigzag_guard("algebraic-closure-of-actual-H", "finite-tables", True)
        with self.assertRaises(ValueError):
            native_zigzag_guard("algebraic-closure-of-actual-H", "actual-alternating-field-embeddings", False)

    def test_bad_order(self):
        with self.assertRaises(ValueError):
            zigzag_audit(0)


if __name__ == "__main__":
    unittest.main()
