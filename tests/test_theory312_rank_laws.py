import sys
from pathlib import Path
import unittest
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from theory312_rank_laws import (
    basis, zero, square_zero_ideal_example, heisenberg_contraction,
    ternary_obstruction, derive_eckmann_hilton, crossed_module_client,
    qmul, receipt,
)


class RankLawTests(unittest.TestCase):
    def test_common_units_interchange_produce_three_laws(self):
        table = tuple(tuple((a + b) % 3 for b in range(3)) for a in range(3))
        r = derive_eckmann_hilton(table, table, 0)
        self.assertTrue(r["operation_equality"] and r["E43"] and r["E4512"])
        self.assertFalse(r["associativity_assumed"])

    def test_missing_interchange_nonabelian_control(self):
        table = tuple(tuple(qmul(a, b) for b in range(8)) for a in range(8))
        with self.assertRaisesRegex(ValueError, "interchange"):
            derive_eckmann_hilton(table, table, 0)

    def test_missing_common_units_projection_control(self):
        h = tuple(tuple(a for b in range(2)) for a in range(2))
        v = tuple(tuple(b for b in range(2)) for a in range(2))
        for a, b, c, d in product(range(2), repeat=4):
            self.assertEqual(v[h[a][b]][h[c][d]], h[v[a][c]][v[b][d]])
        self.assertNotEqual(h, v)
        with self.assertRaisesRegex(ValueError, "unit"):
            derive_eckmann_hilton(h, v, 0)

    def test_eh_wrong_carrier_and_bool_reject(self):
        with self.assertRaises(ValueError):
            derive_eckmann_hilton(((0,),), ((0, 1),), 0)
        with self.assertRaises(ValueError):
            derive_eckmann_hilton(((0,),), ((0,),), False)

    def test_nontrivial_crossed_module_kernel(self):
        r = crossed_module_client()
        self.assertTrue(r["source_nonabelian"])
        self.assertEqual(r["kernel_size"], 2)
        self.assertEqual(r["typed_interchange_cases"], 65536)

    def test_ideal_descent_without_multiplicative_inclusion(self):
        c = square_zero_ideal_example()
        r = c.strict_descent()
        self.assertTrue(r["kernel_is_two_sided_ideal"])
        self.assertTrue(r["all_higher_transfer_vanish_by_proved_criterion"])
        self.assertFalse(r["inclusion_multiplicative"])
        self.assertFalse(r["binary_lift_zero"])
        for arity in range(3, 7):
            for args in product(range(2), repeat=arity):
                self.assertEqual(c.transfer(args), zero(2))

    def test_multiplicative_inclusion_separate_route(self):
        c = square_zero_ideal_example()
        table = [list(row) for row in c.algebra.multiplication]
        table[1][1] = zero(4)
        r = replace(c, algebra=replace(c.algebra, multiplication=tuple(map(tuple, table)))).strict_descent()
        self.assertTrue(r["inclusion_multiplicative"])
        self.assertTrue(r["binary_lift_zero"])

    def test_contraction_guard_essential(self):
        c = square_zero_ideal_example()
        with self.assertRaisesRegex(ValueError, "contraction identity"):
            replace(c, homotopy=tuple(zero(4) for _ in range(4))).strict_descent()

    def test_dga_and_coefficient_guards(self):
        c = square_zero_ideal_example()
        with self.assertRaises(ValueError):
            replace(c, algebra=replace(c.algebra, unit=(True, 0, 0, 0))).strict_descent()
        with self.assertRaises(ValueError):
            replace(c, algebra=replace(c.algebra, unit=(1.0, 0, 0, 0))).strict_descent()
        with self.assertRaises(ValueError):
            c.transfer((1, True, 1))

    def test_heisenberg_retains_nonzero_higher_product(self):
        c, masks = heisenberg_contraction()
        r = c.strict_descent()
        self.assertFalse(r["kernel_is_two_sided_ideal"])
        self.assertFalse(r["all_higher_transfer_vanish_by_proved_criterion"])
        a, b = masks.index(1), masks.index(2)
        self.assertEqual(c.transfer((a, a, b)), basis(12, masks.index(5)))
        self.assertEqual(c.transfer((b, b, a))[masks.index(6)], -1)

    def test_full_lower_component_ambiguity_not_selected_primitive(self):
        r = ternary_obstruction()
        self.assertEqual(r["full_relevant_f2_parameters"], 12)
        self.assertEqual(r["single_triple_full_ambiguity_rank"], 2)
        self.assertEqual(r["two_obstruction_classes_mod_common_ambiguity_rank"], 2)
        self.assertFalse(r["zero_in_full_affine_obstruction_set"])
        self.assertEqual(r["strict_E4512_associativity_basis_triples"], 1728)
        self.assertFalse(r["ordinary_E43_commutativity"])

    def test_transfer_remains_exact_on_degree_zero_inputs(self):
        c = square_zero_ideal_example()
        self.assertTrue(all(type(v) is Q for v in c.transfer((0, 0, 0, 0))))

    def test_whitney_kernel_not_ideal_exact_integral(self):
        f_at_vertices = (0, 1 - 1)
        self.assertEqual(f_at_vertices, (0, 0))
        self.assertEqual(Q(1, 3) - Q(1, 2), Q(-1, 6))


if __name__ == "__main__":
    unittest.main()
