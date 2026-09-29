"""Exact bounded companions; not formal analytic/geometric verification."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import unittest

import theory326_hodge as h


class FixedExtension326(unittest.TestCase):
    def test_operator_translation_and_actual_initial_jets(self):
        self.assertEqual(h.period_series(3), {1: Q(1), 2: Q(1), 3: Q(7, 8)})
        for order in (3, 4, 8, 16, 32):
            z = h.period_series(order)
            residual = h.operator(z)
            self.assertTrue(all(residual.get(n, 0) == 0 for n in range(order-2)))
        # Exact polynomial translation is independent of a finite sample fit.
        for a in (Q(-3), Q(-1), Q(-15, 16), Q(3)):
            e = a+1
            actual = {j: sum(c*e**k for k, c in enumerate(p)) for j, p in h.OPERATOR.items()}
            self.assertEqual(actual[3], a*a*(1-a)**2)
            self.assertEqual(actual[2], 3*a*(1-a)*(1-2*a))
            self.assertEqual(actual[1], 1-7*a+7*a*a)
            self.assertEqual(actual[0], a-Q(1, 2))

    def test_forcing_principal_part_stable_under_more_jets(self):
        for order in (3, 8, 16, 32):
            g = h.log_model_forcing(order)
            self.assertEqual({n: c for n, c in g.items() if n < 0}, {-2: -4, -1: 2})
            self.assertNotIn(-3, g)
        base = h.log_model_forcing(8)
        larger = h.log_model_forcing(16)
        self.assertTrue(all(larger[n] == c for n, c in base.items()))

    def test_holomorphic_perturbation_cannot_remove_poles(self):
        for regular in ({0: Q(1)}, {0: Q(7), 1: Q(-3), 5: Q(11)}, {9: Q(2)}):
            g = h.add(h.log_model_forcing(16), h.operator(regular))
            self.assertEqual({n: c for n, c in g.items() if n < 0}, {-2: -4, -1: 2})

    def test_multiplicity_and_no_numeric_radius(self):
        for m in (-7, 0, 1, 7):
            p = h.fixture()
            p["multiplicity"] = m
            a = h.analysis(p)
            self.assertEqual(a["result"]["forcing_double_pole"], m != 0)
            self.assertEqual(a["result"]["actual_forcing_principal_part_in_units_kappa_over_2pii"],
                             {"-2": -4*m, "-1": 2*m})
            self.assertFalse(a["numeric_regulator_radius_supplied"])

    def test_primitive_bulk_relation_and_extension(self):
        self.assertEqual(h.old_h.primitive_decomposition(h.old_h.BETA), [0, -1, 1, 2])
        for g in (Q(-2), Q(2)):
            self.assertEqual(h.bulk_character(h.old_h.BETA, 3, 2, 1, g), 2)
            self.assertEqual(h.bulk_character(h.old_h.GAMMA, 3, 2, 1, g), g)
            self.assertEqual(h.bulk_character(h.old_h.COMPONENTS[3], 3, 2, 1, g), 6)
        self.assertEqual(h.rational_roots(Q(9, 25)), [Q(-3, 5), Q(3, 5)])
        for rhs in (Q(2), Q(-1), Q(3, 4)):
            self.assertEqual(h.rational_roots(rhs), [])

    def test_cyclic_coefficient_groups_do_not_all_have_two_choices(self):
        for N in range(2, 65):
            for rhs in range(N):
                roots = h.cyclic_roots(N, rhs)
                expected = h.gcd(2, N) if rhs % h.gcd(2, N) == 0 else 0
                self.assertEqual(len(roots), expected)
        self.assertEqual(h.cyclic_roots(5, 1), [3])
        self.assertEqual(h.cyclic_roots(6, 1), [])

    def test_bulk_winding_separate_from_exactifying_phase(self):
        for w in (-3, -2, 0, 1, 2):
            p = h.fixture("phase")
            p["rhs_winding"] = w
            r = h.analysis(p)["result"]
            self.assertEqual(r["bulk_square_root_on_punctured_disk_exists"], w % 2 == 0)
            self.assertEqual(r["exactifying_unit_phase_winding"], -1)
            self.assertFalse(r["exactifying_nonzero_scalar_extends_over_center"])


class RelativeLog326(unittest.TestCase):
    def test_complete_homotopy_family_on_all_generator_pairs(self):
        for t in (Q(-3), Q(-1), Q(0), Q(2, 7), Q(2)):
            for a, b in product(h.DEG, repeat=2):
                self.assertEqual(h.defect(a, b), h.homotopy_boundary(a, b, t))
            out = h.relative_checks(t)
            self.assertTrue(out["F_preserved"])
            self.assertTrue(out["decalage_weight_preserved"])
            self.assertFalse(out["inherited_W_preserved"])
            self.assertGreater(out["weight_raising_pairs"], 0)

    def test_nonzero_defect_and_no_inherited_W_homotopy(self):
        self.assertEqual(h.defect("e", "c0"), {"v": Q(-1)})
        self.assertEqual(h.homotopy_cell("c0", "c0"), {"v": Q(-1)})
        self.assertEqual(h.homotopy_cell("ci", "ci"), {"v": Q(1)})
        for a, b in product(("c0", "ci"), repeat=2):
            self.assertEqual(h.WEIGHT[a]+h.WEIGHT[b]+1, -1)
        self.assertEqual(h.WEIGHT["v"], 0)

    def test_endpoint_symmetry_and_finite_Tate_scaling(self):
        self.assertTrue(h.relative_checks(-1)["endpoint_swap_equivariant"])
        for t in (Q(-2), Q(0), Q(1, 3)):
            self.assertFalse(h.relative_checks(t)["endpoint_swap_equivariant"])
        self.assertTrue(h.relative_checks(-1)["finite_Tate_comparison_commutes"])
        self.assertFalse(h.relative_checks(-1)["singular_Betti_multiplicative_comparison_supplied"])

    def test_strict_fields_no_promotion_and_no_aliasing(self):
        for mode in h.MODES:
            packet = h.fixture(mode)
            saved = deepcopy(packet)
            out = h.receive_packet(packet)
            self.assertTrue(out["accepted"])
            self.assertEqual(packet, saved)
            a = out["analysis"]
            self.assertEqual(a["automatic_promotions"], 0)
            self.assertFalse(a["standing_hard_gate_discharged"])
            self.assertFalse(a["native_categorical_arrow_supplied"])
            a["input"]["mode"] = "changed"
            self.assertEqual(packet, saved)
            bad = {**packet, "promote": True}
            self.assertFalse(h.receive_packet(bad)["accepted"])
        receipt = h.evidence()
        self.assertEqual(len(receipt["hostile_controls"]), 10)
        self.assertTrue(all(x["rejected"] for x in receipt["hostile_controls"]))


if __name__ == "__main__":
    unittest.main()
