import unittest
from fractions import Fraction

from theory266_solid import (
    DenominatorArray, PolyMatrix, bond, build, identity, nilpotent_inverse_check,
    projection, quotient_tower_check, stage, tower_check, zero,
)


class NonstationarySolidTest(unittest.TestCase):
    def test_nonstationary_exact_polynomial_tower(self):
        for m in range(1, 13):
            result = tower_check(m)
            self.assertEqual(result["alpha_00"], {"0": "1"})
            self.assertEqual(result["binary_defect_zero_00"], {str(m): "1"})
            self.assertEqual(result["binary_defect_minus_00"], {str(m + 2): "1"})
            self.assertTrue(result["triple_pasting_exact"])

    def test_ranks_and_torsion_orders_really_change(self):
        for m in range(1, 12):
            a, b = stage(m), stage(m + 1)
            self.assertNotEqual(a["Q"].rows, b["Q"].rows)
            self.assertEqual(a["Q"].entry(0, 0), {m: Fraction(1)})
            self.assertEqual(b["Q"].entry(0, 0), {m + 1: Fraction(1)})

    def test_hostile_deleting_bond_correction_breaks_chain_map(self):
        for m in (1, 3, 8):
            a, b, f = stage(m), stage(m + 1), bond(m)
            # Keeping the corrected zero component but deleting the minus
            # correction is not a chain map, even at untruncated degree m.
            self.assertNotEqual(a["D"] @ f["Gminus"], f["zero"] @ b["D"])

    def test_hostile_zero_composition_filler_has_nonzero_boundary_defect(self):
        for m in (1, 4, 10):
            result = tower_check(m)
            self.assertTrue(result["binary_defect_zero_00"])
            self.assertNotEqual(projection(m, m + 2), zero(m, m + 2))

    def test_hidden_high_order_defect_is_not_an_all_index_identity(self):
        m = 8
        defect = projection(m, m + 2).shift(m)
        self.assertEqual(defect.truncate(m), zero(m, m + 2))
        self.assertNotEqual(defect.truncate(m + 1), zero(m, m + 2))

    def test_nilpotent_tail_inverse_all_pilot_precisions(self):
        for a in range(1, 33):
            self.assertTrue(nilpotent_inverse_check(a, rows=a + 2)["checked"])

    def test_rational_finite_tower_compatibility(self):
        result = quotient_tower_check(16)
        self.assertTrue(result["bounded"]["membership"]["X_global_bound"])
        self.assertTrue(result["degree_growth"]["membership"]["Y_bound_per_degree"])
        self.assertFalse(result["degree_growth"]["membership"]["X_global_bound"])
        self.assertFalse(result["row_growth"]["membership"]["Y_bound_per_degree"])

    def test_explicit_falsifier_beyond_every_sampled_bound(self):
        for family in (DenominatorArray(s=1), DenominatorArray(r=1), DenominatorArray(r=1, s=1)):
            for exponent in range(65):
                point = family.global_falsifier(exponent)
                self.assertNotEqual((family.p ** exponent * family.coefficient(*point)).denominator, 1)

    def test_integral_and_rational_polynomial_arithmetic(self):
        matrix = identity(3).scale(Fraction(1, 3)).shift(2)
        self.assertEqual(matrix @ identity(3).scale(3), identity(3).shift(2))
        self.assertEqual(matrix.truncate(2), zero(3, 3))

    def test_exact_input_guards(self):
        for value in (0, True, 1.5, 17):
            with self.assertRaises(ValueError):
                stage(value)
        for packet in ({"p": 4}, {"p": True}, {"r": -1}, {"s": 0.1}, {"c": True}):
            with self.assertRaises(ValueError):
                DenominatorArray(**packet)
        for coefficient in (True, 0.5):
            with self.assertRaises(ValueError):
                PolyMatrix(1, 1, {(0, 0, 0): coefficient})
        with self.assertRaises(ValueError):
            identity(2) @ identity(3)

    def test_authority_and_pinned_source(self):
        result = build()
        self.assertTrue(result["proved_with_source_scoped_foundations"]["integral_E_compact"])
        self.assertEqual(result["automatic_promotions"], 0)
        for field in ("native_solid_category_evaluator", "finite_prefix_proves_infinite_comparison",
                      "E_tensor_arbitrary_module_is_ordinary_t_completion",
                      "arbitrary_nonstationary_algebraization", "full_higher_coherent_enhancement",
                      "discrete_completion_solid_object_identified", "lean_verified"):
            self.assertFalse(result[field])


if __name__ == "__main__":
    unittest.main()
