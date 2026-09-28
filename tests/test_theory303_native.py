"""Exact native-curvature companions and literal-service hostile controls."""
import copy
import unittest

import sympy as sp

from apoly import theory303_native as native


def term(coefficient, powers):
    return {"coefficient": coefficient, "powers": powers}


def zero():
    return {"numerator": [], "denominators": []}


class Theory303NativeTests(unittest.TestCase):
    def test_actual_receiver_noncommutative_identities(self):
        rows = native.matrix_checks()
        self.assertEqual([row["size"] for row in rows], [5, 7])
        self.assertEqual(rows[0]["degree_two_extreme_residual"], "-2/u")
        self.assertEqual(rows[1]["degree_two_extreme_residual"], "6/u")

    def test_first_order_centralizer_correction_is_unique(self):
        theta = (1-native.U)/2
        right_theta = theta.xreplace(native.action(1))
        self.assertEqual(sp.expand(theta-right_theta), -native.U)
        self.assertEqual(sp.cancel(1+(theta-right_theta)/native.U), 0)

    def test_degree_two_commutator_actions(self):
        action = native.action(2)
        self.assertEqual(sp.expand(native.S-action[native.S]
                                   -native.U*(native.Y1-native.B)), 0)
        self.assertEqual(action[native.B]-native.B, native.Y2-native.B)
        self.assertEqual(action[native.U], native.U)

    def test_prefix_images_have_beta_or_identity_diagonal(self):
        q = native.S**2+native.B*native.S+native.B**3+1
        for prefix in (0, 1, 2):
            value = q.xreplace(native.action(prefix)).subs(
                {native.Y1: native.B, native.Y2: native.B}, simultaneous=True)
            expected = q.subs(native.S, native.S+native.B*native.U) if prefix == 1 else q
            self.assertEqual(sp.expand(value-expected), 0)

    def test_nontrivial_prefix_fractions_leave_same_obstruction(self):
        x = {"numerator": [term("2/3", [1, 0, -1, 2, 0]), term(-1, [0, 1, 1, 0, 1])],
             "denominators": [{"prefix": 1, "source": [term(1, [1, 0]), term(-1, [0, 1])]},
                              {"prefix": 2, "source": [term(1, [0, 1])]}]}
        y = {"numerator": [term(3, [0, 0, 2, 1, 2])],
             "denominators": [{"prefix": 0, "source": [term(1, [1, 0])]}]}
        result = native.construct({"x": x, "y": y})
        self.assertEqual(result["quotient_residual"], "-1/u")
        self.assertFalse(result["restricted_correction_possible"])
        self.assertFalse(result["all_filtered_K_sections_excluded"])
        self.assertEqual(len(result["denominator_certificates"]["x"]), 2)

    def test_illicit_fraction_field_repair_has_zero_denominator(self):
        y = 1/(native.U**2*(native.Y1-native.B))
        self.assertEqual(sp.cancel(-1/native.U+native.U*(native.Y1-native.B)*y), 0)
        self.assertEqual((native.Y1-native.B).subs(native.Y1, native.B), 0)
        # A source declaration cannot smuggle in a Y variable.
        with self.assertRaises(ValueError):
            native.construct({"x": zero(), "y": {"numerator": [], "denominators": [
                {"prefix": 1, "source": [term(1, [0, 0, 0, 1, 0])]}]}})

    def test_denominator_cancellation_is_checked_at_source(self):
        bad = {"numerator": [], "denominators": [{"prefix": 1,
            "source": [term(1, [1, 0]), term(-1, [1, 0])]}]}
        with self.assertRaises(ValueError):
            native.construct({"x": bad, "y": zero()})

    def test_guards_reject_untyped_or_approximate_inputs(self):
        packet = {"x": zero(), "y": zero()}
        for value in (None, [], "zero", {**packet, "all_I2": True}):
            with self.assertRaises(ValueError):
                native.construct(value)
        for coefficient in (True, 0.25, "u", "1/0", 10**7):
            bad = copy.deepcopy(packet)
            bad["x"]["numerator"] = [term(coefficient, [0, 0, 0, 0, 0])]
            with self.assertRaises(ValueError):
                native.construct(bad)
        for exponent in (True, 0.5, -1, 5):
            bad = copy.deepcopy(packet)
            bad["x"]["numerator"] = [term(1, [exponent, 0, 0, 0, 0])]
            with self.assertRaises(ValueError):
                native.construct(bad)
        for prefix in (True, -1, 3, 1.0):
            bad = copy.deepcopy(packet)
            bad["x"]["denominators"] = [{"prefix": prefix, "source": [term(1, [1, 0])]}]
            with self.assertRaises(ValueError):
                native.construct(bad)

    def test_service_caps_and_scope_boundaries(self):
        packet = {"x": zero(), "y": zero()}
        result = native.construct(packet)
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertFalse(result["arbitrary_native_ideal_membership_decided"])
        self.assertFalse(result["solid_realization_excluded"])
        for field, content in (("numerator", [term(1, [0, 0, 0, 0, 0])]*25),
                               ("denominators", [{"prefix": 0, "source": [term(1, [1, 0])]}]*9)):
            bad = copy.deepcopy(packet)
            bad["x"][field] = content
            with self.assertRaises(ValueError):
                native.construct(bad)


if __name__ == "__main__":
    unittest.main()
