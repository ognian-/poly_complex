from fractions import Fraction
import unittest

from theory253_mellin_probe import finite_atomic_packet


class MellinProbe(unittest.TestCase):
    def setUp(self):
        self.atoms = [("zero", 0, Fraction(5)), ("e1", 2, Fraction(1, 2)),
                      ("e2", 2, Fraction(3, 2)), ("e3", 3, Fraction(1))]

    def test_zero_projection_and_residues(self):
        with self.assertRaisesRegex(ValueError, "zero atom"):
            finite_atomic_packet(self.atoms, subtract_zero_mode=False)
        row = finite_atomic_packet(self.atoms, subtract_zero_mode=True, through=2)
        self.assertEqual(row["zero_mass"], "5")
        self.assertEqual(row["moments"], ["3", "7", "17"])
        self.assertEqual(row["gamma_pole_residues"], ["3", "-7", "17/2"])
        self.assertEqual(row["gamma_pole_orders"], [1, 1, 1])

    def test_lossless_fold_vs_pole_order(self):
        row = finite_atomic_packet(self.atoms, subtract_zero_mode=True)
        self.assertEqual(row["folded_positive_atoms"]["2"]["addresses"], ["e1", "e2"])
        self.assertEqual(row["folded_positive_atoms"]["2"]["weight"], "2")
        self.assertTrue(all(order == 1 for order in row["gamma_pole_orders"]))
        with self.assertRaisesRegex(ValueError, "distinct"):
            finite_atomic_packet(self.atoms + [("e1", 4, Fraction(1))],
                                 subtract_zero_mode=True)

    def test_empty_or_zero_weight_measure_has_no_poles(self):
        for atoms in ([], [("empty", 2, Fraction(0))],
                      [("only_zero", 0, Fraction(3))]):
            row = finite_atomic_packet(atoms, subtract_zero_mode=True, through=2)
            self.assertEqual(row["moments"], ["0", "0", "0"])
            self.assertEqual(row["gamma_pole_orders"], [0, 0, 0])


if __name__ == "__main__":
    unittest.main()
