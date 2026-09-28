"""Exact local tests; the all-degree native theorem is a written proof."""
from itertools import product
import unittest

from apoly.theory304_native import (
    ONE, add, commutator, construct, gauge_checks, generator,
    inverse_one_plus, matrix_checks, multiply, scale,
)


class NativeCurvedOreTests(unittest.TestCase):
    def test_exact_relations(self):
        c, e, s, u, ui = (generator(t) for t in ("C", "e", "s", "u", "uinv"))
        self.assertEqual(commutator(s, c, 5), scale(multiply(ui, multiply(e, e, 5), 5), -1))
        self.assertEqual(commutator(s, e, 5), scale(multiply(u, multiply(c, e, 5), 5), -1))
        self.assertEqual(add(multiply(e, u, 5), multiply(u, e, 5)), {})
        self.assertEqual(commutator(c, u, 5), {})

    def test_normalizer_keeps_word_order(self):
        out = construct({"precision": 4, "terms": [
            {"coefficient": 1, "word": ["C", "e"]},
            {"coefficient": -1, "word": ["e", "C"]}]})
        self.assertEqual(len(out["normal_terms"]), 2)

    def test_associativity_with_parity_and_curvature(self):
        atoms = [generator(t) for t in ("s", "C", "e", "u", "uinv")]
        for a, b, c in product(atoms, repeat=3):
            self.assertEqual(multiply(multiply(a, b, 5), c, 5),
                             multiply(a, multiply(b, c, 5), 5))
        # Longer mixed words force second derivatives, not only quadratic rules.
        a = multiply(atoms[0], atoms[0], 5)
        b = add(multiply(atoms[1], atoms[2], 5), atoms[4])
        c = add(multiply(atoms[1], atoms[1], 5), atoms[2])
        self.assertEqual(multiply(multiply(a, b, 5), c, 5),
                         multiply(a, multiply(b, c, 5), 5))

    def test_precision_functoriality(self):
        words = [["s", "s", "C", "C", "e"], ["e", "s", "C", "u", "s"]]
        for word in words:
            upper = construct({"precision": 7, "terms": [{"coefficient": "2/3", "word": word}]})
            for precision in range(1, 7):
                lower = construct({"precision": precision, "terms": [{"coefficient": "2/3", "word": word}]})
                retained = [row for row in upper["normal_terms"] if row["word"].count("e") < precision]
                self.assertEqual(lower["normal_terms"], retained)

    def test_inverse_and_nonaugmentation_guard(self):
        e, c = generator("e"), generator("C")
        tail = add(e, multiply(c, e, 5))
        inv = inverse_one_plus(tail, 5)
        self.assertEqual(multiply(add(ONE, tail), inv, 5), ONE)
        self.assertEqual(multiply(inv, add(ONE, tail), 5), ONE)
        with self.assertRaises(ValueError):
            inverse_one_plus(c, 5)

    def test_changed_theta_gauge(self):
        result = gauge_checks()
        self.assertTrue(result["inner_gauge_identity"])
        self.assertEqual(result["curvature_after_changed_lift"][0]["coefficient"], "-1/u")
        self.assertEqual(result["theta_plus_e_quadratic_defect_for_u"][0]["coefficient"], "4")

    def test_independent_native_matrix_reconstruction(self):
        self.assertEqual(matrix_checks()["exact_normal_word_reconstructions"], 6)

    def test_input_guards(self):
        good = {"precision": 3, "terms": []}
        bad = [dict(good, precision=True), dict(good, precision=0),
               dict(good, precision=8), dict(good, extra=1),
               {"precision": 3, "terms": [{"coefficient": 1.0, "word": []}]},
               {"precision": 3, "terms": [{"coefficient": True, "word": []}]},
               {"precision": 3, "terms": [{"coefficient": "u", "word": []}]},
               {"precision": 3, "terms": [{"coefficient": 1, "word": ["Cinv"]}]},
               {"precision": 3, "terms": [{"coefficient": 1, "word": ["s"] * 13}]},
               {"precision": 3, "terms": [{"coefficient": 1, "word": []}] * 33},
               {"precision": 3, "terms": [{"coefficient": 1, "word": ["C"] * 12}] * 9}]
        for packet in bad:
            with self.assertRaises(ValueError):
                construct(packet)

    def test_authority_and_hostile_commutative_flattening(self):
        out = construct({"precision": 3, "terms": [
            {"coefficient": 1, "word": ["s", "C"]},
            {"coefficient": -1, "word": ["C", "s"]}]})
        self.assertEqual(out["normal_terms"], [{"coefficient": "-1/u", "word": ["e", "e"], "s_power": 0}])
        for key in ("automatic_promotions", "full_native_PBW", "commutative_K_section", "actual_E_nonzero_oracle"):
            self.assertFalse(out[key])


if __name__ == "__main__":
    unittest.main()
